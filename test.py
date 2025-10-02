import joblib
simple_features = joblib.load('simplified_feature_names.pkl')
print("Simplified model expects these features:")
for feature in simple_features:
    print(f"  - {feature}")