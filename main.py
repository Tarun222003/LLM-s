from transformers import pipeline

generator = pipeline('text-generation', model="distilbert/distilgpt2")

result = generator("Ai is transforming the world by", max_length=50, num_return_sequences=1)
print(result)
