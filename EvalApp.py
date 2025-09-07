from langchain_core.prompts import PromptTemplate
from langchain_google_genai import GoogleGenerativeAI
import dotenv
import pandas as pd
import os
import json
 
dotenv.load_dotenv()
input_folder = "Output"
output_file = "answer.json"

student = []


for filename in os.listdir(input_folder):
    if filename.endswith(".sql"):
        filepath = os.path.join(input_folder, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read().strip()
        student_id = os.path.splitext(filename)[0]
        student.append({"student_id": student_id, "Answer": content})



with open(output_file, "w", encoding="utf-8") as json_file:
    json.dump(student, json_file, indent=4, ensure_ascii=False)
print(f" Collected {len(student)} files into {output_file}")



with open("Question.txt","r", encoding="utf-8") as f:
	Question = f.read().strip()

with open("answer.json","r", encoding="utf-8") as f:
	Answer = f.read().strip()



unified_prompt = PromptTemplate(
	input_variables=["Question", "Answer"],
	template="""
You are now Evaluator and need to evaluvate the MySQL queries for set of questions provided in JSON Format.
The answer to be evaluated delimited by triple backticks is
The 
```
{Answer}
```
Do not make any assumptions or inferences beyond what is clearly stated in the answer.
Do not assume any additional information other than what is provided in the question.
Do add marks only for fully correct answers based on its correctness, completeness, and relevance to the question.
Ignore incorrect datatype used, formatting, comments, or variable names while evaluation.
Please evaluate each query strictly based on the information explicitly provided in the question and schema.
Do no assume answer for missing questions.
Do not include the any data from the Output format.

Here is the set of questions to be evaluated demimited by triple backticks:
```
{Question}
```
Each question includes the maximum marks indicated within square brackets (e.g., [5] means the maximum score for that question is 5 marks). 
Match Suitable answer from the given set of questions.
Do not add marks multiple times for the same question.
Do Validate for all the questions.
Do not miss any part of the format.
Include all the parts of the format.

Provide the output only in the JSON format as shown in the example below:
Example
[
    {{
        "student_id": "student1",
        "evaluations": [
            {{
                "question_number": 1,
                "is_correct": true,
                "reason": "Correctly created Authors and Books tables with constraints and inserted 3+ records.",
                "marks_awarded": 6
            }},
            {{
                "question_number": 2,
                "is_correct": true,
                "reason": "Correct ALTER TABLE syntax for adding PageCount.",
                "marks_awarded": 1
            }}
        ],
        "summary": {{
            "total_questions": 10,
            "correct_answers": 9,
            "total_marks": 13
        }}
    }}
    Provide the output only in the JSON format as shown in the example above.
    Award marks if the syntax is correct even if the data is not matching.
    Do not award marks if the syntax is incorrect.
    Do not include any data from the Output format.
    Do not award marks for missing answers.
    Give the ouput in proper JSON format.
    """
)

llm = GoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.2, max_output_tokens=1000)

prompt_text = unified_prompt.format(
	Question=Question,
	Answer=Answer
)


response = llm.generate([prompt_text])
result = response.generations[0][0].text
print(result)
# json_str = result.replace("Evaluation Results: ```json", "").replace("```", "").strip()
# data = json.loads(json_str)
# print(data)
# excel_file = "Evaluation_Results.xlsx"
# if os.path.exists(excel_file):
#     # Load existing file
#     with pd.ExcelWriter(excel_file, mode="a", if_sheet_exists="overlay", engine="openpyxl") as writer:
#         # Find the last row in sheet
#         startrow = writer.sheets['Sheet1'].max_row
#         df.to_excel(writer, index=False, header=False, startrow=startrow, sheet_name="Sheet1")
# else:
#     # Create new file
#     df.to_excel(excel_file, index=False, sheet_name="Sheet1")

# print(f"✅ Data appended to {excel_file}") 

