FROM python:3.12-slim 
# temel imaj 
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
# ilki gereksiz .pyc dosyalarının oluşmasını engeller, 
# ikincisi logların anında görünmesini sağlar.
WORKDIR /app
# çalışma dizinini /app olarak ayarlıyoruz.
COPY requirements.txt .
# bagimlilik listesini konteynere kopyalıyoruz.
RUN pip install --no-cache-dir -r requirements.txt
# bagimliliklari yukluyoruz. 
# --no-cache-dir pip'in cache kullanmasını engeller, böylece imaj boyutu küçülür.
COPY . .
# uygulama dosyalarını konteynere kopyalıyoruz.
RUN useradd --create-home appuser
USER appuser
# güvenlik icin kendi kullanıcı hesabımızı oluşturuyoruz ve root yerine bu kullanıcı ile çalışıyoruz.
EXPOSE 5000
# konteynerin 5000 portunu dış dünyaya açıyoruz. Flask varsayılan olarak 5000 portunu kullanır.
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
# Konteyner başlatıldığında gunicorn ile Flask uygulamasını çalıştırıyoruz.
# app:app ifadesi, app.py dosyasındaki app nesnesini ifade eder.