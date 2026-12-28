import os
import socket
from datetime import datetime, timezone
# ortam değişkenlerini okumak (os), makinenin adını almak (socket) ve saati almak (datetime) için.

import psycopg2
# Python'dan PostgreSQL'e bağlanan kütüphane

from flask import Flask, jsonify
# Flask web framework'ünü ve JSON yanıtları oluşturmak için jsonify fonksiyonunu içe aktarıyoruz.

app = Flask(__name__)
# Flask uygulamasını başlatıyoruz ve __name__ değişkenini kullanarak uygulamanın adını belirliyoruz.

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
# Uygulamanın sürümünü ortam değişkenlerinden alıyoruz. Eğer ortam değişkeni yoksa varsayılan olarak "1.0.0" kullanıyoruz.

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=3,
    )

# connect_timeout=3: 3 saniye içinde bağlanamazsa hata verecek.

@app.route("/")
# Bu dekoratör, "/" yoluna yapılan HTTP GET isteklerini home fonksiyonuna yönlendirir.  
def home():
    return jsonify(
        message="Hello from AWS Terraform Docker App!",
        version=APP_VERSION,
        hostname=socket.gethostname(),
        time=datetime.now(timezone.utc).isoformat(),
    )
# home fonksiyonu, uygulamanın ana sayfasına yapılan isteklerde JSON formatında bir yanıt döndürür. 
# Yanıt, bir mesaj, uygulama sürümü, makine adı ve UTC zamanını içerir.
# hostname=socket.gethostname(): cevabı hangi sunucunun (ya da konteynerin) verdiğini gösterir. 
# Sonra load balancer arkasında istekler farklı sunuculara gidince bunu görerek fark edeceğiz.

@app.route("/health")
def health():
    return jsonify(status="ok"), 200
# Load balancer uygulama sağlıklı mı diye bu adrese bakacak

@app.route("/db-check")
def db_check():
    if not os.getenv("DB_HOST"):
        return jsonify(status="not_configured", detail="DB_HOST is not set"), 503
    try:
        conn = get_db_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()[0]
        finally:
            conn.close()
        return jsonify(status="ok", postgres=version)
    except psycopg2.Error:
        app.logger.exception("Database connection failed")
        return jsonify(status="error", detail="database unreachable"), 503

# db ye baglanıp SELECT version(); sorgusunu çalıştırır.
# ayar yoksa veya baglantı kurulamazsa 503 döner.
if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)

# Bu blok, dosyayı python app.py ile çalıştırınca devreye girer. 
# host="0.0.0.0" önemlidir, çünkü konteynerin dışından gelen bağlantıları kabul etmesini sağlar. 
# 127.0.0.1 yazsan konteynerin dışından erişemezdin.

# /health bilerek veritabanına dokunmuyor. 
# Load balancer bu adrese bakacak. Db de kısa bir sorun olunca /health da başarısız olsaydı load balancer sağlıklı sunucuları da devre dışı bırakırdı. 
# Db kontrolünü ayrı bir endpoint'te tutmak daha güvenli.
# Hata detayını kullanıcıya vermiyoruz 
# ("database unreachable"), asıl hata sadece log'a yazılıyor. İç yapıyı dışarıya sızdırmamak iyi bir alışkanlık.