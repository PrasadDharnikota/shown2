# import pandas as pd
# import numpy as np
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import classification_report, accuracy_score
# import joblib

# def create_synthetic_data(num_samples=1000):
#     """
#     Creates synthetic web page features and labels for training.
#     Features extracted by vulnerability_detector.py are:
#     1. 'forms': Number of forms on the page (int)
#     2. 'scripts': Number of scripts on the page (int)
#     3. 'missing_csp': Missing Content-Security-Policy header (1 if missing, 0 if present)
#     """
#     data = []
    
#     for _ in range(num_samples):
#         # Generate random features
#         forms = np.random.randint(0, 10)
#         scripts = np.random.randint(0, 20)
#         missing_csp = np.random.randint(0, 2)
        
#         # Rule-based synthetic labeling
#         if missing_csp == 1 and scripts < 5 and forms < 2:
#             label = 'Misconfiguration'
#         elif forms > 2 and scripts < 10:
#             # Lots of forms tend to be associated with SQLi vectors in this synthetic setup
#             label = 'SQL Injection'
#         elif scripts > 5 and missing_csp == 1:
#             # Lots of scripts + missing CSP is a strong indicator of XSS risk
#             label = 'XSS'
#         else:
#             # Default to a random assignment weighted towards Misconfiguration or XSS
#             label = np.random.choice(['Misconfiguration', 'SQL Injection', 'XSS'], p=[0.5, 0.2, 0.3])
            
#         data.append({
#             'forms': forms,
#             'scripts': scripts,
#             'missing_csp': missing_csp,
#             'label': label
#         })
        
#     return pd.DataFrame(data)

# def train_and_save_model():
#     print("[*] Generating synthetic training data...")
#     df = create_synthetic_data(2000)
    
#     # Feature columns expected by vulnerability_detector.py
#     X = df[['forms', 'scripts', 'missing_csp']]
#     y = df['label']
    
#     X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
#     print("[*] Training RandomForestClassifier...")
#     # We use a RandomForestClassifier, which works well for tabular data
#     model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=5)
#     model.fit(X_train, y_train)
    
#     print("\n[*] Evaluating model...")
#     y_pred = model.predict(X_test)
#     print(classification_report(y_test, y_pred))
#     print(f"Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")
    
#     print(f"\n[*] Model classes: {model.classes_}")
    
#     # Save the model
#     model_path = 'vulnerability_model.pkl'
#     joblib.dump(model, model_path)
#     print(f"[+] Model successfully saved to {model_path}")

# if __name__ == "__main__":
#     train_and_save_model()
