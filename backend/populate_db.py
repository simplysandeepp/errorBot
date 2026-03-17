from .rag_retriever import add_knowledge_entry

def populate_initial_data():
    data = [
        ("python", "IndexError", "You tried to access a list position that doesn't exist.", "Check the list length using len(list) before accessing.", "Lists in Python are 0-indexed, meaning the first element is at index 0 and the last is at len-1."),
        ("python", "IndentationError", "Your code's indentation is inconsistent or missing.", "Ensure all lines in a block are indented by the same number of spaces (usually 4).", "Python uses indentation to define code blocks instead of curly braces."),
        ("javascript", "ReferenceError: x is not defined", "You are trying to use a variable that hasn't been declared.", "Declare the variable using 'let', 'const', or 'var' before using it.", "Always initialize your variables to avoid undefined behavior."),
        ("java", "NullPointerException", "You are calling a method or accessing a field on an object that is 'null'.", "Ensure the object is initialized with 'new' before use.", "Use null checks (if (obj != null)) to safely handle optional objects.")
    ]
    
    for entry in data:
        add_knowledge_entry(*entry)

if __name__ == "__main__":
    from .database import init_db
    init_db()
    populate_initial_data()
    print("Initial knowledge base populated.")
