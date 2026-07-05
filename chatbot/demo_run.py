from pathlib import Path
import sys
try:
    import nlp_ml
except Exception as e:
    print('Failed to import nlp_ml:', e)
    sys.exit(1)

print('SKLEARN_AVAILABLE =', getattr(nlp_ml, 'SKLEARN_AVAILABLE', False))
if not getattr(nlp_ml, 'SKLEARN_AVAILABLE', False):
    print('Required ML dependencies are not installed. Install with: pip install -r ../requirements.txt')
    sys.exit(2)

texts = [
    'hello', 'hi there', 'good morning',
    'goodbye', 'see you', 'farewell',
    'I need help', 'can you assist me', 'please help'
]
labels = [
    'greeting', 'greeting', 'greeting',
    'farewell', 'farewell', 'farewell',
    'request', 'request', 'request'
]

model_path = nlp_ml.train_model(texts, labels)
print('Trained model saved to', model_path)

print("Sample predictions:")
for t in ['hello', 'goodbye', 'please help']:
    print(f"  '{t}' -> {nlp_ml.predict(t)[0]}")
