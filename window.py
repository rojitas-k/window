from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
from random import randint

app = QApplication([])
main_win = QWidget()
main_win.show()
#! título de la ventana
main_win.setWindowTitle('Lotería (dinero)')

'''ponerle un ícono a la ventana '''
main_win.setWindowIcon(QIcon('icono.jpg'))

#? tamaño de la ventana
main_win.resize(350, 200)
#main_win.setFixedSize(350, 200)

#* widgets
butt = QPushButton('Generar')
text = QLabel('Click para buscar el GANADOR')
line = QVBoxLayout()
winner = QLabel('?')

# ubicación del widget
line.addWidget(text, alignment = Qt.AlignCenter)
line.addWidget(winner, alignment = Qt.AlignCenter)
line.addWidget(butt, alignment = Qt.AlignCenter)

#!Generaror de números aleatorios
def show_winner():
    number = randint(0,100)
    winner.setText(str(number))
    text.setText('Ganador:')

butt.clicked.connect(show_winner)

main_win.setLayout(line)
main_win.show()
app.exec_()