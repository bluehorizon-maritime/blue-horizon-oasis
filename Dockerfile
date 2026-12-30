FROM python:3.12-slim
WORKDIR /app
COPY oasis ./oasis
COPY arena ./arena
COPY tests ./tests
RUN useradd --create-home oasis
USER oasis
CMD ["python", "-m", "unittest", "discover", "-s", "tests", "-v"]
