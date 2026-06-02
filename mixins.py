from datetime import datetime

class LogMixin:

    def log(self, aktivitas):
        print(
            f"[{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}] {aktivitas}"
        )


class ValidasiMixin:

    def validasi_harga(self, harga):
        return harga > 0

    def validasi_jumlah(self, jumlah):
        return jumlah >= 0

    def validasi_kursi(self, kursi):
        return kursi != ""