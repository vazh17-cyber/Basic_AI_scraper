from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import time

def safe_invoke(chain, payload, retries=2):
    print(payload)
    for _ in range(retries):
        try:
            return chain.invoke(payload)
        except Exception:
            time.sleep(1)
    return False

template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {parse_description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."
)

model = OllamaLLM(model="qwen3:1.7b")

def filter_chunks(chunks, query):
    keywords = query.lower().split()
    filtered = []
    for chunk in chunks:
        if any(k in chunk.lower() for k in keywords):
            filtered.append(chunk)
    return filtered

def parse_with_ollama(dom_chunks, parse_description):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model
    parsed_results = []
    filtered_chunks = filter_chunks(dom_chunks, parse_description)
    for i, chunk in enumerate(filtered_chunks, start=1):
        response = safe_invoke(
            chain,
            {"dom_content": chunk, "parse_description": parse_description}
        )
        if not response:
            raise Exception("No response from the LLM")
        print(f"Parsed batch: {i} of {len(dom_chunks)}")
        parsed_results.append(response)
    return "\n".join(parsed_results)