from app.rag_chain import generate_answer

def run_agents(query : str):
    response = generate_answer(query)
    return response