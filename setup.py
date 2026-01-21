# setup.py
from setuptools import setup, find_packages

setup(
            name="pycolmap-custom",
                version="0.1.0",
                    description="Customized version of pycolmap",
                        author="ubinya",
                            author_email="kochiyabaka@outlook.com",
                                packages=find_packages(),
                                    install_requires=[
                                                "numpy",
                                                        # 添加其他依赖
                                                            ],
                                        python_requires=">=3.6",
                                        )
