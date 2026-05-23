# 1. 파이썬 3.11 버전이 설치된 가벼운 리눅스(slim)를 기본 베이스로 사용합니다.
FROM python:3.11-slim

# 2. 파이썬이 소스코드(.py)를 컴파일할 때 .pyc 파일을 생성하지 않도록 설정 (용량 절약)
ENV PYTHONDONTWRITEBYTECODE 1

# 3. 파이썬의 출력(print 등)이 버퍼링 없이 즉시 터미널 로그에 찍히도록 설정 (디버깅 용이)
ENV PYTHONUNBUFFERED 1

# 4. 가상 컴퓨터 내부의 작업 공간을 '/code' 폴더로 지정합니다.
WORKDIR /code

# 5. 내 컴퓨터의 requirements.txt를 가상 컴퓨터의 /code/ 폴더로 복사합니다.
COPY requirements.txt /code/

# 6. 복사된 메모장을 읽어서 필요한 파이썬 패키지들을 가상 컴퓨터에 설치합니다.
RUN pip install --no-cache-dir -r requirements.txt

# 7. 현재 내 컴퓨터의 모든 소스코드를 가상 컴퓨터의 /code/ 내부로 복사합니다.
COPY . /code/