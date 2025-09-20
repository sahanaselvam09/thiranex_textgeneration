# ai_text_app.py

from transformers import pipeline
import textwrap

# Load a stronger Hugging Face model (better than GPT-2)
print("Loading model... please wait ⏳")
generator = pipeline("text-generation", model="EleutherAI/gpt-neo-1.3B")

def wrap_output(text):
    return textwrap.fill(text, width=100)

def story_generator():
    print("\n📖 Story Generator")
    hints = input("Enter hints/keywords for your story: ")
    prompt = f"Write a creative short story using the following hints: {hints}\n\nStory:\n"
    result = generator(prompt, max_length=300, temperature=0.8, do_sample=True)
    print("\nGenerated Story:\n")
    print(wrap_output(result[0]['generated_text']))

def poem_generator():
    print("\n✒ Poem Generator")
    rhymes = input("Enter rhyming words (comma separated): ")
    theme = input("Enter the theme or meaning of the poem: ")
    prompt = f"Write a beautiful poem about {theme} that includes rhyming words: {rhymes}.\n\nPoem:\n"
    result = generator(prompt, max_length=200, temperature=0.9, do_sample=True)
    print("\nGenerated Poem:\n")
    print(wrap_output(result[0]['generated_text']))

def resume_builder():
    print("\n📄 Resume Builder")
    name = input("Full Name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    education = input("Education (Degree, University, Year): ")
    skills = input("Skills (comma separated): ")
    experience = input("Work Experience (Company, Role, Duration): ")
    projects = input("Projects (Title - Short Description): ")
    achievements = input("Achievements: ")

    prompt = f"""
    Create a professional and clean resume using the following details:
    Name: {name}
    Email: {email}
    Phone: {phone}
    Education: {education}
    Skills: {skills}
    Experience: {experience}
    Projects: {projects}
    Achievements: {achievements}
    
    Resume:
    """
    result = generator(prompt, max_length=400, temperature=0.7, do_sample=True)
    print("\nGenerated Resume:\n")
    print(wrap_output(result[0]['generated_text']))

def main():
    while True:
        print("\n===== AI Text Generator App =====")
        print("1. Generate Story")
        print("2. Generate Poem")
        print("3. Build Resume")
        print("4. Exit")
        
        choice = input("Choose an option (1/2/3/4): ")
        
        if choice == "1":
            story_generator()
        elif choice == "2":
            poem_generator()
        elif choice == "3":
            resume_builder()
        elif choice == "4":
            print("Exiting... Goodbye! 👋")
            break
        else:
            print("Invalid choice, please try again.")

main()
