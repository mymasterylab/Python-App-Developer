import sys
import os
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from PySide6.QtUiTools import QUiLoader
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MUSIC_DIR = os.path.join(BASE_DIR, "music")

class MusicPlayer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("02 · Music Player")

        # 1. Load visual design from Qt Designer & Session 1 theme
        self.ui = QUiLoader().load(os.path.join(BASE_DIR, "player.ui"))
        layout = QVBoxLayout(self)
        layout.addWidget(self.ui)
        #add from previous lesson
        theme_path = os.path.join(BASE_DIR, "theme.qss")
        if os.path.exists(theme_path):
            with open(theme_path) as theme_file:
                self.setStyleSheet(theme_file.read())

        # 2. Set up media player + speakers
        self.player = QMediaPlayer()
        self.audio = QAudioOutput()
        self.player.setAudioOutput(self.audio)
        self.audio.setVolume(0.5)

        # 3. Load songs from the music/ folder
        self.songs = [f for f in os.listdir(MUSIC_DIR) if f.endswith((".mp3", ".wav"))]
        self.ui.playlist.addItems(self.songs)

        # 4. Connect signals to slots
        self.ui.playlist.itemDoubleClicked.connect(lambda: self.play_song(self.ui.playlist.currentRow()))
        self.ui.playButton.clicked.connect(self.toggle_play)
        self.ui.nextButton.clicked.connect(lambda: self.skip(1))
        self.ui.prevButton.clicked.connect(lambda: self.skip(-1))
        self.ui.volumeSlider.valueChanged.connect(lambda v: self.audio.setVolume(v / 100))
        self.ui.seekSlider.sliderMoved.connect(self.player.setPosition)
        self.player.positionChanged.connect(self.update_time)
        self.player.durationChanged.connect(self.ui.seekSlider.setMaximum)

    def play_song(self, row):
        if not self.songs or row < 0:
            return
        self.ui.playlist.setCurrentRow(row)
        path = os.path.join(MUSIC_DIR, self.songs[row])
        self.player.setSource(QUrl.fromLocalFile(path))
        self.player.play()
        self.ui.songTitle.setText(self.songs[row])
        self.ui.playButton.setText("Pause")

    def toggle_play(self):
        if self.player.playbackState() == QMediaPlayer.PlayingState:
            self.player.pause()
            self.ui.playButton.setText("Play")
        else:
            self.player.play()
            self.ui.playButton.setText("Pause")

    def skip(self, step):
        if self.songs:
            next_row = (self.ui.playlist.currentRow() + step) % len(self.songs)
            self.play_song(next_row)

    def update_time(self, ms):
        if not self.ui.seekSlider.isSliderDown():
            self.ui.seekSlider.setValue(ms)
        total = self.player.duration()
        fmt = lambda t: f"{(t // 1000) // 60}:{(t // 1000) % 60:02d}"
        self.ui.timeLabel.setText(f"{fmt(ms)} / {fmt(total)}")

app = QApplication(sys.argv)
win = MusicPlayer()
win.show()
sys.exit(app.exec())