# python + pytest + pyenv

### 1. pyenvの有効化

```
brew install pyenv
```

### 2. pyenv内pythonインストール

```
pyenv install 3.17
```

### 3. プロジェクトの作成

任意のプロジェクトディレクトリを作り中で以下を実行

```
python -m venv .venv
```
上記でできたファイルをgitに登録


### 4. プロジェクトを情報の有効化

プロジェクトをgit pullした後以下を実行する。

```
sourece {プロジェクトディレクトリ}/.env/bin/activate
```

### 5. 依存ライブラリのインストール

プロジェクトをgit pullした後以下を実行する。

```
sourece {プロジェクトディレクトリ}/.env/bin/activate
```

### 6. pytestの実行

```
$ pytest
============================================= test session starts ==============================================
platform darwin -- Python 3.13.2, pytest-8.4.2, pluggy-1.6.0
rootdir: /Users/kaoru/private/Projects/python_pyenv_pytest/tests
configfile: pytest.ini
collected 1 item                                                                                               

unit/test_funcs.py .                                                                                     [100%]

============================================== 1 passed in 0.01s ===============================================
```

### Lambdaで使う場合

AWS lambdaでパッケージを利用するためパッケージのzip化方法を記載

```
pip install -r requirements.txt -t package/
```

```
cd package
zip -r ../deployment_package.zip .    # ライブラリ部分を zip
cd ..

zip deployment_package.zip lambda_function.py  
```