from graph import create_workflow

def main():
    print("--- Generating Graph Visualization ---")
    app = create_workflow()
    
    print("\n1. ASCII Representation (Terminal):")
    print("-" * 30)
    try:
        print(app.get_graph().print_ascii())
    except Exception as e:
        print(f"ASCII View not available: {e}")
        
    print("\n2. Mermaid Representation (Copy to https://mermaid.live/):")
    print("-" * 30)
    # Generate mermaid code
    mermaid_code = app.get_graph().draw_mermaid()
    print(mermaid_code)
    
    # Save Mermaid code to a file
    with open("graph_structure.mmd", "w") as f:
        f.write(mermaid_code)
    print("\nMermaid code saved to 'graph_structure.mmd'")
    
    print("\n3. Generating Image (PNG)...")
    import base64
    import requests
    
    # Encode mermaid code for the mermaid.ink service
    base64_string = base64.b64encode(mermaid_code.encode('ascii')).decode('ascii')
    image_url = f"https://mermaid.ink/img/{base64_string}"
    
    try:
        response = requests.get(image_url)
        if response.status_code == 200:
            with open("graph_visualization.png", "wb") as f:
                f.write(response.content)
            print(" SUCCESS: Graph saved as 'graph_visualization.png'")
        else:
            print(f"FAILED to generate image: {response.status_code}")
    except Exception as e:
        print(f"ERROR: {e}")
if __name__ == "__main__":
    main()
