# -*- coding: utf-8 -*-
"""
RAPIRO シリアル制御クラス
"""
import threading
import serial

class RapiroController:
    def __init__(self, port: str, baudrate: int = 57600, timeout: float = 1.0):
        """シリアルポートを開く"""
        print(f"[RapiroController] シリアルポート接続: {port} @ {baudrate}bps")
        self.ser = serial.Serial(port, baudrate, timeout=timeout)
        self.lock = threading.Lock()

    def move_servo(self, servo_id: int, angle: int, t: int = 50):
        """
        サーボを動かす
          servo_id: 0～11
          angle:    0～180
          t:        動作想定時間（ミリ秒）
        """
        # コマンド末尾に必ず '\n' を付与
        cmd = (
            f"#P"
            f"S{servo_id:02d}"
            f"A{angle:03d}"
            f"T{t:03d}"
            + "\n"
        )
        with self.lock:
            # デバッグ: 送信コマンドを出力
            print(f"[move_servo] send: {cmd.strip()}")
            self.ser.write(cmd.encode('utf-8'))
            self.ser.flush()  # バッファ内も強制送出

    def close(self):
        """シリアルを閉じる"""
        print("[RapiroController] シリアルポートクローズ")
        self.ser.close()
