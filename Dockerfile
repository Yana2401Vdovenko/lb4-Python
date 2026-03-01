FROM python:3.12

WORKDIR /Vdovenko
COPY . .

RUN pip install --upgrade pip
RUN pip install -r requirements_gtrans3.txt

CMD ["python", "gtrans3.py"]