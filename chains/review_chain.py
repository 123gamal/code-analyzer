from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from models.output_structures import ReviewOutput


# Create a PydanticOutputParser from our ReviewOutput model
parser = PydanticOutputParser(pydantic_object=ReviewOutput)


prompt_template = """
You are an expert code reviewer. Analyze the CODE and return a JSON strictly matching the provided output schema.


CODE:
{code}


Return output using these format instructions:
{format_instructions}


Guidelines:
- Detect problems such as bugs, incorrect logic, syntax issues, unclear variable names, missing returns, off-by-one, performance issues, and code smells.
- For each issue provide: problem (short description), line (approximate line number), solution (concise suggested fix).
- Do not include security-focused issues (skip secrets, injections, etc.).
- Return only valid JSON following the schema.
"""


prompt = PromptTemplate(
input_variables=["code"],
partial_variables={"format_instructions": parser.get_format_instructions()},
template=prompt_template,
)




def build_prompt(code: str) -> str:
    return prompt.format(code=code)




def parse_output(raw_text: str):
    return parser.parse(raw_text)