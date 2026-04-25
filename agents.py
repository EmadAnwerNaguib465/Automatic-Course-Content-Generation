import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from state import GraphState

load_dotenv()

def get_llm():
    llm_type = os.getenv("LLM_TYPE", "ollama").lower()
    print(f"--- Initializing LLM: {llm_type} ---")
    
    if llm_type == "ollama":
        model_name = os.getenv("OLLAMA_MODEL", "qwen3.5:9b")
        base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        return ChatOllama(model=model_name, base_url=base_url)
    else:
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in environment variables")
        return ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=api_key)

def syllabus_agent(state: GraphState) -> GraphState:
    print("--- Syllabus Agent: Starting... ---")
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "You are an expert curriculum designer. Create a structured course syllabus for: {course_input}. "
        "Include topics, weeks, and learning objectives. Output in markdown format."
    )
    chain = prompt | llm
    print(f"--- Syllabus Agent: Calling Ollama for '{state['course_input']}'... ---")
    result = chain.invoke({"course_input": state["course_input"]})
    print("--- Syllabus Agent: Done! ---")
    state["syllabus"] = result.content
    state["current_agent"] = "Syllabus Agent"
    return state

def notes_agent(state: GraphState) -> GraphState:
    print("--- Notes Agent: Starting... ---")
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Based on the following syllabus, produce detailed lecture notes:\n\n{syllabus}"
    )
    chain = prompt | llm
    print("--- Notes Agent: Calling Ollama... ---")
    result = chain.invoke({"syllabus": state["syllabus"]})
    print("--- Notes Agent: Done! ---")
    state["notes"] = result.content
    state["current_agent"] = "Notes Agent"
    return state

def slides_agent(state: GraphState) -> GraphState:
    print("--- Slides Agent: Starting... ---")
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Convert the following lecture notes into slide-like bullet points:\n\n{notes}"
    )
    chain = prompt | llm
    print("--- Slides Agent: Calling Ollama... ---")
    result = chain.invoke({"notes": state["notes"]})
    print("--- Slides Agent: Done! ---")
    state["slides"] = result.content
    state["current_agent"] = "Slides Agent"
    return state

def quiz_agent(state: GraphState) -> GraphState:
    print("--- Quiz Agent: Starting... ---")
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Create a set of quizzes and problem sets based on this syllabus and notes:\n\nSyllabus:\n{syllabus}\n\nNotes:\n{notes}"
    )
    chain = prompt | llm
    print("--- Quiz Agent: Calling Ollama... ---")
    result = chain.invoke({"syllabus": state["syllabus"], "notes": state["notes"]})
    print("--- Quiz Agent: Done! ---")
    state["assessments"] = result.content
    state["current_agent"] = "Quiz Agent"
    return state

def lab_agent(state: GraphState) -> GraphState:
    print("--- Lab Agent: Starting... ---")
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Design simple lab exercises or practical tasks for this course:\n\nSyllabus:\n{syllabus}"
    )
    chain = prompt | llm
    print("--- Lab Agent: Calling Ollama... ---")
    result = chain.invoke({"syllabus": state["syllabus"]})
    print("--- Lab Agent: Done! ---")
    state["labs"] = result.content
    state["current_agent"] = "Lab Agent"
    return state

def reviewer_agent(state: GraphState) -> GraphState:
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(
        "Check consistency between all outputs. Ensure they align with the syllabus.\n\n"
        "Syllabus: {syllabus}\n"
        "Notes: {notes}\n"
        "Slides: {slides}\n"
        "Assessments: {assessments}\n"
        "Labs: {labs}\n\n"
        "Provide a consistency report."
    )
    chain = prompt | llm
    result = chain.invoke({
        "syllabus": state["syllabus"],
        "notes": state["notes"],
        "slides": state["slides"],
        "assessments": state["assessments"],
        "labs": state["labs"]
    })
    state["review_feedback"] = result.content
    state["current_agent"] = "Reviewer Agent"
    return state

def chat_agent(state: GraphState) -> dict:
    print("--- Chat Agent: Thinking... ---")
    llm = get_llm()
    
    # Construct a strong context from whatever is available in the state
    syllabus = state.get('syllabus', 'No syllabus generated yet.')
    notes = state.get('notes', 'No notes generated yet.')
    course_input = state.get('course_input', 'Unknown topic')
    
    context = f"""
    You are a helpful teaching assistant for the course: {course_input}
    
    COURSE CONTEXT:
    Syllabus: {syllabus}
    Lecture Notes: {notes}
    """
    
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    chat_messages = [SystemMessage(content=context)]
    
    # LangGraph with operator.add will have the full history in state['messages']
    for msg in state.get('messages', []):
        if msg['role'] == 'user':
            chat_messages.append(HumanMessage(content=msg['content']))
        else:
            chat_messages.append(AIMessage(content=msg['content']))
            
    result = llm.invoke(chat_messages)
    
    # We only return the NEW message, LangGraph's operator.add will append it to the state
    return {"messages": [{"role": "assistant", "content": result.content}], "current_agent": "Chat Agent"}
