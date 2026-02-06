"""
GPU Test Script for TensorFlow
Tests if TensorFlow can detect and use your GPU
"""

import sys
import os

def test_gpu():
    print("=" * 60)
    print("TensorFlow GPU Detection Test")
    print("=" * 60)
    
    # Python info
    print(f"\n[1] Python Version: {sys.version}")
    print(f"    Executable: {sys.executable}")
    
    # TensorFlow import and version
    print("\n[2] TensorFlow Import...")
    try:
        import tensorflow as tf
        print(f"    TensorFlow Version: {tf.__version__}")
    except ImportError as e:
        print(f"    ERROR: TensorFlow not installed - {e}")
        return False
    
    # GPU detection
    print("\n[3] GPU Detection...")
    gpus = tf.config.list_physical_devices('GPU')
    
    if gpus:
        print(f"    Found {len(gpus)} GPU(s):")
        for i, gpu in enumerate(gpus):
            print(f"      [{i}] {gpu.name}")
            
        # Try to get GPU details
        try:
            for gpu in gpus:
                details = tf.config.experimental.get_device_details(gpu)
                if details:
                    print(f"          Device: {details.get('device_name', 'Unknown')}")
                    print(f"          Compute Capability: {details.get('compute_capability', 'Unknown')}")
        except Exception as e:
            print(f"    Note: Could not get GPU details - {e}")
    else:
        print("    WARNING: No GPUs detected!")
        print("\n    Possible causes:")
        print("    - CUDA Toolkit not installed")
        print("    - cuDNN not installed or not in PATH")
        print("    - Incompatible TensorFlow/CUDA versions")
        print("    - GPU driver issues")
        return False
    
    # Test GPU computation
    print("\n[4] GPU Computation Test...")
    try:
        with tf.device('/GPU:0'):
            # Create test tensors
            a = tf.random.normal([1000, 1000])
            b = tf.random.normal([1000, 1000])
            
            # Matrix multiplication
            import time
            start = time.time()
            c = tf.matmul(a, b)
            # Force execution
            c.numpy()
            elapsed = time.time() - start
            
            print(f"    Matrix multiplication (1000x1000): {elapsed:.4f} seconds")
            print("    GPU computation: SUCCESS")
    except Exception as e:
        print(f"    ERROR: GPU computation failed - {e}")
        return False
    
    # Memory info
    print("\n[5] GPU Memory Info...")
    try:
        gpu_devices = tf.config.list_physical_devices('GPU')
        if gpu_devices:
            # Enable memory growth to avoid taking all GPU memory
            for gpu in gpu_devices:
                tf.config.experimental.set_memory_growth(gpu, True)
            print("    Memory growth enabled for all GPUs")
    except Exception as e:
        print(f"    Note: Could not configure memory - {e}")
    
    # CUDA/cuDNN versions (if available)
    print("\n[6] Build Information...")
    try:
        build_info = tf.sysconfig.get_build_info()
        print(f"    CUDA Version: {build_info.get('cuda_version', 'N/A')}")
        print(f"    cuDNN Version: {build_info.get('cudnn_version', 'N/A')}")
        print(f"    Is CUDA Build: {build_info.get('is_cuda_build', 'N/A')}")
    except Exception as e:
        print(f"    Could not get build info: {e}")
    
    print("\n" + "=" * 60)
    print("GPU TEST PASSED - TensorFlow can use your GPU!")
    print("=" * 60)
    return True


def check_cuda_installation():
    """Check if CUDA toolkit is accessible"""
    print("\n[CUDA Installation Check]")
    
    cuda_paths = [
        r"C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA",
        r"C:\CUDA",
    ]
    
    for path in cuda_paths:
        if os.path.exists(path):
            print(f"  Found CUDA at: {path}")
            versions = os.listdir(path) if os.path.isdir(path) else []
            for v in versions:
                print(f"    - Version: {v}")
            return True
    
    print("  CUDA Toolkit not found in standard locations")
    print("  You may need to install CUDA Toolkit from:")
    print("  https://developer.nvidia.com/cuda-toolkit-archive")
    return False


if __name__ == "__main__":
    check_cuda_installation()
    success = test_gpu()
    sys.exit(0 if success else 1)
