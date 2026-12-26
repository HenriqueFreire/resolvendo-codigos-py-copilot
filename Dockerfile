FROM python:3.13-alpine

WORKDIR /app

COPY concat_dados.py repet_txt.py ope_mat.py par_impar.py media_notas.py palindromo.py ./
COPY tests ./tests

RUN adduser -D -H appuser
USER appuser

CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
