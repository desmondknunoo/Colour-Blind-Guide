#!/usr/bin/env python3
"""
Convert TensorFlow.js model to TFLite format for Flutter integration.
"""

import os
import subprocess
import sys

def install_dependencies():
    """Install required packages."""
    packages = ['tensorflowjs', 'tensorflow']
    for package in packages:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', package, '-q'])

def main():
    # Paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    js_model_dir = os.path.join(script_dir, 'js_model')
    saved_model_dir = os.path.join(script_dir, 'saved_model')
    tflite_path = os.path.join(script_dir, 'model.tflite')
    labels_path = os.path.join(script_dir, 'labels.txt')
    
    print("Installing dependencies...")
    install_dependencies()
    
    import tensorflowjs as tfjs
    import tensorflow as tf
    
    print(f"Loading TensorFlow.js model from: {js_model_dir}")
    
    # Convert TF.js to Keras model
    model = tfjs.converters.load_keras_model(os.path.join(js_model_dir, 'model.json'))
    
    print("Model loaded successfully!")
    print(f"Input shape: {model.input_shape}")
    print(f"Output shape: {model.output_shape}")
    
    # Save as SavedModel format first
    print(f"Saving as SavedModel to: {saved_model_dir}")
    model.save(saved_model_dir)
    
    # Convert to TFLite
    print("Converting to TFLite...")
    converter = tf.lite.TFLiteConverter.from_saved_model(saved_model_dir)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_model = converter.convert()
    
    # Save TFLite model
    with open(tflite_path, 'wb') as f:
        f.write(tflite_model)
    
    print(f"TFLite model saved to: {tflite_path}")
    print(f"Model size: {os.path.getsize(tflite_path) / 1024 / 1024:.2f} MB")
    
    # Create labels file
    labels = ['orange', 'green', 'red', 'yellow', 'blue']
    with open(labels_path, 'w') as f:
        for label in labels:
            f.write(f"{label}\n")
    
    print(f"Labels saved to: {labels_path}")
    print("\nConversion complete!")

if __name__ == '__main__':
    main()
