FROM python:3.12-slim AS fabrication
WORKDIR /fabrication
RUN pip install --no-cache-dir pillow
COPY make_cover.py hide.py ./
RUN python make_cover.py
RUN python hide.py cover.png paysage.png "CIEL{les_pixels_parlent}"

FROM python:3.12-slim
WORKDIR /srv
COPY --from=fabrication /fabrication/paysage.png .
EXPOSE 8080
CMD ["python", "-m", "http.server", "8080"]
