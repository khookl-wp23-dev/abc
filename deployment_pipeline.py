import joblib
import pickle
import os

# Function to save objects as pickle and joblib files

def save_objects(objects, output_dir):
    """Save models, scalers, and preprocessing objects to the specified directory as pickle and joblib files."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for name, obj in objects.items():
        # Save as pickle
        pickle_path = os.path.join(output_dir, f'{name}.pkl')
        with open(pickle_path, 'wb') as f:
            pickle.dump(obj, f)

        # Save as joblib
        joblib_path = os.path.join(output_dir, f'{name}.joblib')
        joblib.dump(obj, joblib_path)

# Example usage:
if __name__ == '__main__':
    # Define your models and preprocessors here
    models_and_scalers = {
        'model_name': model,  # Replace 'model_name' and 'model' with your object names
    }
    save_objects(models_and_scalers, 'output')  # Specify your desired output directory
