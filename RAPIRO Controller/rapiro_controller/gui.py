# -*- coding: utf-8 -*-
"""
Tkinter でコントローラ GUI を作成
"""
import threading
import tkinter as tk
from tkinter import ttk
from .controller import RapiroController

class App(tk.Tk):
    def __init__(self, port: str):
        super().__init__()
        self.title("RAPIRO Controller")
        self.geometry("600x600")

        # シリアル制御クラスを生成
        self.controller = RapiroController(port=port)

        # スライダー格納用
        self.scales = {}

        frame = ttk.Frame(self, padding=10)
        frame.pack(expand=True, fill=tk.BOTH)

        # 0～11 のサーボ用スライダーを2列×6行で配置
        for i in range(12):
            row = i // 2
            col = (i % 2) * 2

            lbl = ttk.Label(frame, text=f"サーボ {i:02d}")
            lbl.grid(row=row, column=col, padx=5, pady=5, sticky="w")

            scale = ttk.Scale(
                frame, from_=0, to=180, orient=tk.HORIZONTAL,
                command=self._make_handler(i)
            )
            scale.set(90)
            scale.grid(row=row, column=col+1, padx=5, pady=5, sticky="ew")

            frame.columnconfigure(col+1, weight=1)
            self.scales[i] = scale

        # ウィンドウを閉じるときにシリアルも閉じる
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _make_handler(self, servo_id: int):
        def handler(val):
            angle = int(float(val))
            # 別スレッドで送信してGUIを固まらせない
            threading.Thread(
                target=self.controller.move_servo,
                args=(servo_id, angle),
                daemon=True
            ).start()
        return handler

    def _on_close(self):
        self.controller.close()
        self.destroy()
