from setuptools import setup, find_packages

print('Found packages:', find_packages())
setup(
    description='HMR2 as a package',
    name='hmr2',
    packages=find_packages(),
    install_requires=[
        'gdown',
        'numpy',                # 取消严格版本限制，防止与 Colab 环境冲突
        'torch',                # 直接使用 Colab 原生支持 GPU 的新版 PyTorch
        'torchvision',          # 同上
        'pytorch-lightning',    # 取消版本限制，以适配新版 PyTorch
        'smplx==0.1.28',
        'pyrender',
        'opencv-python',
        'yacs',
        'scikit-image',
        'einops',
        'timm==0.6.12',
        'webdataset',
        'dill',
        'pandas',
        'chumpy @ git+https://github.com/mattloper/chumpy',
    ],
    extras_require={
        'all': [
            'detectron2 @ git+https://github.com/facebookresearch/detectron2',
        ],
    },
)