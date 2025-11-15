from flask import Flask, request, jsonify
from flask_cors import CORS # Import the CORS library
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer

import inference_preprocessing

app = Flask(__name__)

# This one line enables Cross-Origin requests from your extension
# This is a critical step.
CORS(app) 

@app.route('/analyze', methods=['POST'])
def analyze_log():

    # Get the log text from the extension
    data = request.get_json()
    log_text = data.get('log_text', '')
    # Print the received log to your terminal so you can see it worked
    print("\n--- RECEIVED LOG TEXT ---")
    print(log_text)
    print("-------------------------\n")

    # --- SEND A FAKE VERDICT --- [USE FOR TESTING]
    # # We will send a different verdict based on the text
    # status_to_send = "Safe"
    # reason_to_send = "TEST: Looks harmless."
    # if "error" in log_text.lower():
    #     status_to_send = "Malicious"
    #     reason_to_send = "TEST: Detected the word 'error'."
    # elif "warn" in log_text.lower():
    #     status_to_send = "Suspicious"
    #     reason_to_send = "TEST: Detected the word 'warn'."

    # The model prediction pipeline
    model = joblib.load('sumit_ml_awslog_model.pkl')
    pipeline = Pipeline([
        ('preprocessing', FunctionTransformer(inference_preprocessing.preprocess_text)),
        ('model', model)
    ])
    pred_array = pipeline.predict(log_text)

    if all(p == 'Safe' for p in pred_array):
        status_to_send = "Safe"
        reason_to_send = "All log lines were classified as Safe."
    else:
        status_to_send = "Suspicious"
        reason_to_send = "One or more log lines were classified as not Safe."

    # 4. Return the JSON verdict to the extension
    verdict = {
        "status": status_to_send,
        "reason": reason_to_send
    }
    return jsonify(verdict)

if __name__ == '__main__':
    print("****************************************************")
    print("Starting fake test server on http://127.0.0.1:8080...")
    print("Listening for requests from your extension...")
    print("****************************************************")
    app.run(host='127.0.0.1', port=8080)