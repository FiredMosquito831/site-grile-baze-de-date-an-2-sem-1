import json
import re
import os

def parse_mcq_txt(input_file, output_file):
    questions = []
    current_question = None
    id_counter = 1
    
    # regex for "1. Question text"
    question_pattern = re.compile(r'^(\d+)\.\s+(.*)')
    # regex for "a) Answer text" or "a ) Answer text"
    option_pattern = re.compile(r'^([a-e])\s*\)\s*(.*)')
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Check for question start
        q_match = question_pattern.match(line)
        if q_match:
            if current_question:
                questions.append(current_question)
            
            current_question = {
                "id": id_counter,
                "question": q_match.group(2).strip(),
                "answers": []
            }
            id_counter += 1
            continue
            
        # Check for option
        o_match = option_pattern.match(line)
        if o_match and current_question:
            opt_text = o_match.group(2).strip()
            is_correct = False
            if "(Correct)" in opt_text:
                is_correct = True
                opt_text = opt_text.replace("(Correct)", "").strip()
            
            current_question["answers"].append({
                "text": opt_text,
                "isCorrect": is_correct
            })
            continue
            
        # Handle multi-line questions (if any)
        if current_question and not line.startswith("###"):
            # If it's not a question or option and not a header, append to current question or last answer
            if current_question["answers"]:
                current_question["answers"][-1]["text"] += " " + line
            else:
                current_question["question"] += " " + line

    # Append the last question
    if current_question:
        questions.append(current_question)

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=4, ensure_ascii=False)
    
    print(f"Successfully converted {len(questions)} questions to {output_file}")

if __name__ == "__main__":
    # Get the directory of the current script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, "generated_set.txt")
    output_path = os.path.join(script_dir, "generated_set.json")
    
    parse_mcq_txt(input_path, output_path)
