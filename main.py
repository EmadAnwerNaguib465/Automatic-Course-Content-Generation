import os
import uuid
import gradio as gr
from dotenv import load_dotenv
from graph import create_workflow

# Load environment variables
load_dotenv()

def generate_course(course_description):
    app = create_workflow()
    session_id = str(uuid.uuid4())[:8]
    thread_id = f"session_{session_id}"
    config = {"configurable": {"thread_id": thread_id}}
    
    initial_state = {
        "course_input": course_description,
        "syllabus": "",
        "notes": "",
        "slides": "",
        "assessments": "",
        "labs": "",
        "review_feedback": "",
        "messages": [],
        "current_agent": ""
    }
    
    current_state = initial_state
    print(f"\n🚀 Starting New Pipeline Session: {session_id}")
    
    for output in app.stream(initial_state, config=config):
        for node_name, state_update in output.items():
            print(f"✅ Agent [{node_name}] finished its task.")
            current_state.update(state_update)
            yield (
                current_state.get("syllabus", ""),
                current_state.get("notes", ""),
                current_state.get("slides", ""),
                current_state.get("assessments", ""),
                current_state.get("labs", ""),
                current_state.get("review_feedback", ""),
                thread_id
            )

def chat_response(user_message, history, thread_id):
    if not thread_id:
        return "Please generate a course first!", history
        
    if history is None:
        history = []
        
    app = create_workflow()
    config = {"configurable": {"thread_id": thread_id}}
    new_message = {"role": "user", "content": user_message}
    
    new_state = app.invoke({"messages": [new_message]}, config=config)
    updated_messages = new_state.get("messages", [])
    
    return "", updated_messages

def main():
    with gr.Blocks(title="AI Course Content Generator", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 🎓 AI Course Content Generation Pipeline")
        
        session_id_state = gr.State()
        
        with gr.Row():
            course_input = gr.Textbox(label="Course Title/Description", placeholder="e.g., Python Basics", lines=2)
            generate_btn = gr.Button("🚀 Generate Pipeline", variant="primary")
            
        with gr.Tabs():
            with gr.TabItem("Syllabus"):
                syllabus_out = gr.Markdown()
            with gr.TabItem("Lecture Notes"):
                notes_out = gr.Markdown()
            with gr.TabItem("Slides"):
                slides_out = gr.Markdown()
            with gr.TabItem("Quizzes"):
                quiz_out = gr.Markdown()
            with gr.TabItem("Labs"):
                lab_out = gr.Markdown()
            with gr.TabItem("Reviewer"):
                review_out = gr.Markdown()
            with gr.TabItem("💬 Chat Assistant"):
                chatbot = gr.Chatbot(label="Course Assistant")
                chat_input = gr.Textbox(placeholder="Ask about the course...")
                send_btn = gr.Button("Send")

        generate_btn.click(
            fn=generate_course,
            inputs=course_input,
            outputs=[syllabus_out, notes_out, slides_out, quiz_out, lab_out, review_out, session_id_state]
        )
        
        send_btn.click(
            fn=chat_response,
            inputs=[chat_input, chatbot, session_id_state],
            outputs=[chat_input, chatbot]
        )
        
    demo.launch()

if __name__ == "__main__":
    main()
