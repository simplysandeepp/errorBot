from .database import get_db_connection
from .embedding_service import generate_embeddings

def retrieve_relevant_context(code: str, query: str, language: str = None):
    """
    Retrieves similar coding patterns from the KB, filtered by language to avoid hallucinations.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Filter by language if provided to avoid cross-language hallucinations
    if language and language != 'unknown':
        search_term = f"%{query}%" if query else "%%"
        cursor.execute("""
            SELECT * FROM knowledge_base 
            WHERE language = ? AND (explanation LIKE ? OR error_pattern LIKE ?)
            LIMIT 3
        """, (language, search_term, search_term))
    else:
        # Fallback if language is unknown
        search_term = f"%{query}%" if query else "%%"
        cursor.execute("""
            SELECT * FROM knowledge_base 
            WHERE explanation LIKE ? OR error_pattern LIKE ?
            LIMIT 3
        """, (search_term, search_term))
    
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for row in rows:
        results.append({
            "language": row["language"],
            "error": row["error_pattern"],
            "explanation": row["explanation"],
            "fix": row["fix"],
            "tip": row["tip"]
        })
    
    return results

def add_knowledge_entry(language, error_pattern, explanation, fix, tip):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO knowledge_base (language, error_pattern, explanation, fix, tip)
    VALUES (?, ?, ?, ?, ?)
    ''', (language, error_pattern, explanation, fix, tip))
    conn.commit()
    conn.close()
