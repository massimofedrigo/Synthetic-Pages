import sqlite3
from pathlib import Path
import logging

# Database configuration
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / 'algo_wiki.db'

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)


def get_connection():
    """Create and return a database connection"""
    return sqlite3.connect(DB_PATH)


def save_algorithm(algorithm_data):
    """
    Save a new algorithm to the database along with its implementations and categories
    :param algorithm_data: Dictionary containing algorithm fields, implementations and categories
    :return: ID of the created algorithm
    """
    required_fields = ['name', 'slug', 'description', 'long_description',
                       'avg_time', 'space', 'difficulty']

    # Validate required fields
    for field in required_fields:
        if field not in algorithm_data:
            raise ValueError(f"Missing required field: {field}")

    # Prepare data with default values
    data = {
        'name': algorithm_data['name'],
        'slug': algorithm_data['slug'],
        'description': algorithm_data['description'],
        'long_description': algorithm_data['long_description'],
        'year': algorithm_data.get('year'),
        'author': algorithm_data.get('author'),
        'curiosities': algorithm_data.get('curiosities'),
        'best_time': algorithm_data.get('best_time'),
        'avg_time': algorithm_data['avg_time'],
        'worst_time': algorithm_data.get('worst_time'),
        'space': algorithm_data['space'],
        'stability': int(algorithm_data.get('stability', False)),
        'inplace': int(algorithm_data.get('inplace', False)),
        'difficulty': algorithm_data['difficulty']
    }

    columns = ', '.join(data.keys())
    placeholders = ', '.join(['?'] * len(data))

    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor()

        # Insert algorithm
        cursor.execute(
            f"INSERT INTO algorithms ({columns}) VALUES ({placeholders})",
            tuple(data.values())
        )
        algorithm_id = cursor.lastrowid

        # Save categories if they exist
        categories = algorithm_data.get('categories', [])
        if categories:
            save_categories(conn, algorithm_id, categories)

        # Save implementations if they exist
        if any(lang in algorithm_data for lang in ['c', 'cpp', 'python']):
            save_implementation(conn, algorithm_id, algorithm_data)

        conn.commit()
        logging.info(f"Algorithm saved successfully with implementations and categories. ID: {algorithm_id}")
        return algorithm_id

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        logging.error(f"Error saving algorithm: {str(e)}")
        raise
    finally:
        if conn:
            conn.close()


def save_categories(conn, algorithm_id, categories):
    """
    Save categories for an algorithm
    :param conn: Database connection
    :param algorithm_id: ID of the parent algorithm
    :param categories: List of category names
    """
    cursor = conn.cursor()
    for category in categories:
        # Normalize category name to lowercase
        category_name = category.strip().lower()

        if not category_name:
            continue

        try:
            # Insert or ignore category
            cursor.execute(
                "INSERT OR IGNORE INTO categories (name) VALUES (?)",
                (category_name,)
            )

            # Get category ID
            cursor.execute(
                "SELECT id FROM categories WHERE name = ?",
                (category_name,)
            )
            category_id = cursor.fetchone()[0]

            # Link algorithm to category
            cursor.execute(
                "INSERT OR IGNORE INTO algorithm_category (algorithm_id, category_id) VALUES (?, ?)",
                (algorithm_id, category_id)
            )

            logging.info(f"Linked category '{category_name}' to algorithm {algorithm_id}")

        except sqlite3.Error as e:
            logging.error(f"Error saving category '{category_name}': {str(e)}")
            raise


def save_implementation(conn, algorithm_id, algorithm_data):
    """
    Save implementations for an algorithm
    :param conn: Database connection
    :param algorithm_id: ID of the parent algorithm
    :param algorithm_data: Dictionary containing implementation code
    """
    cursor = conn.cursor()
    for lang in ['c', 'cpp', 'python']:
        code = algorithm_data.get(lang)
        if code and code.strip():  # Check if code exists and is non-empty
            try:
                cursor.execute(
                    "INSERT INTO implementations (algorithm_id, language, code) VALUES (?, ?, ?)",
                    (algorithm_id, lang, code.strip())
                )
                logging.info(f"Saved {lang} implementation for algorithm {algorithm_id}")
            except sqlite3.Error as e:
                logging.error(f"Error saving {lang} implementation: {str(e)}")
                raise


def get_algorithm(algorithm_id):
    """
    Retrieve an algorithm by ID
    :param algorithm_id: ID of the algorithm to retrieve
    :return: Dictionary with algorithm data or None if not found
    """
    try:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM algorithms WHERE id = ?", (algorithm_id,))
        row = cursor.fetchone()

        if row:
            # Convert row to dictionary
            algorithm = dict(zip(row.keys(), row))
            # Convert boolean fields
            algorithm['stability'] = bool(algorithm['stability'])
            algorithm['inplace'] = bool(algorithm['inplace'])
            return algorithm
        return None
    except sqlite3.Error as e:
        logging.error(f"Error retrieving algorithm {algorithm_id}: {str(e)}")
        raise
    finally:
        conn.close()


def update_algorithm(algorithm_id, improved_data):
    """
    Update an existing algorithm
    :param algorithm_id: ID of the algorithm to update
    :param improved_data: Dictionary with fields to update
    :return: Number of affected rows
    """
    if not improved_data:
        raise ValueError("No update data provided")

    # Prepare update fields
    updates = []
    values = []

    # Map of valid fields and their conversion needs
    valid_fields = {
        'name': str,
        'slug': str,
        'description': str,
        'long_description': str,
        'year': int,
        'author': str,
        'curiosities': str,
        'best_time': str,
        'avg_time': str,
        'worst_time': str,
        'space': str,
        'stability': lambda x: int(bool(x)),
        'inplace': lambda x: int(bool(x)),
        'difficulty': int
    }

    for field, value in improved_data.items():
        if field in valid_fields:
            try:
                # Convert value to appropriate type
                converted_value = valid_fields[field](value)
                updates.append(f"{field} = ?")
                values.append(converted_value)
            except (ValueError, TypeError) as e:
                logging.warning(f"Invalid value for {field}: {value} - {str(e)}")

    if not updates:
        raise ValueError("No valid fields to update")

    values.append(algorithm_id)
    update_stmt = ', '.join(updates)

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"UPDATE algorithms SET {update_stmt} WHERE id = ?",
            values
        )
        conn.commit()
        affected = cursor.rowcount
        if affected > 0:
            logging.info(f"Algorithm {algorithm_id} updated successfully")
        else:
            logging.warning(f"No algorithm found with ID: {algorithm_id}")
        return affected
    except sqlite3.Error as e:
        logging.error(f"Error updating algorithm {algorithm_id}: {str(e)}")
        raise
    finally:
        conn.close()
