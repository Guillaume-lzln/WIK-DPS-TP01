FROM python:alpine
WORKDIR /app
ADD . .
RUN pip install -r requirements.txt

RUN addgroup -S appgroup && adduser -S appuser -G appgroup && chown -R root:appgroup /app
USER appuser

EXPOSE 8080
CMD ["python", "run.py"]

# docker build -t wik-dps-tp02 .
# docker run -d -p 8080:8080 --name wik-dps-tp02 IMAGE_ID
# docker scout quickview IMAGE_ID
# docker scout cves IMAGE_ID