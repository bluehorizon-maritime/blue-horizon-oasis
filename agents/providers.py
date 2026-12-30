"""Live provider adapters. Credentials are read by SDKs from environment."""
def propose(provider, model, prompt):
    if provider == "openai":
        from openai import OpenAI
        result = OpenAI(timeout=30, max_retries=0).responses.create(model=model, input=prompt, max_output_tokens=512)
        return result.output_text
    if provider == "anthropic":
        from anthropic import Anthropic
        result = Anthropic(timeout=30, max_retries=0).messages.create(model=model, max_tokens=512, messages=[{"role":"user","content":prompt}])
        return "".join(block.text for block in result.content if block.type == "text")
    if provider == "google":
        from google import genai
        from google.genai import types
        client = genai.Client(http_options=types.HttpOptions(timeout=30000))
        return client.models.generate_content(model=model, contents=prompt, config=types.GenerateContentConfig(max_output_tokens=512)).text or ""
    raise ValueError("Unsupported provider")
