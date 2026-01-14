from happytransformer import HappyGeneration, GENSettings

# Load GPT-Neo 125M model
happy_gen = HappyGeneration("GPT-NEO", "EleutherAI/gpt-neo-125M")
def generate_story(prompt):
    if not isinstance(prompt, str):
        prompt = "Once upon a time,"
    settings = GENSettings(max_length=1500, temperature=0.7, top_k=50)
    result = happy_gen.generate_text(prompt, args=settings)
    return result.text
