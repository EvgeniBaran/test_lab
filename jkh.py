# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'jkh.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDialog,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_dialogMain(object):
    def setupUi(self, dialogMain):
        if not dialogMain.objectName():
            dialogMain.setObjectName(u"dialogMain")
        dialogMain.resize(900, 600)
        dialogMain.setMinimumSize(QSize(0, 600))
        dialogMain.setMaximumSize(QSize(900, 900))
        dialogMain.setToolTipDuration(0)
        dialogMain.setLayoutDirection(Qt.LeftToRight)
        dialogMain.setAutoFillBackground(False)
        self.mainContainer = QWidget(dialogMain)
        self.mainContainer.setObjectName(u"mainContainer")
        self.mainContainer.setGeometry(QRect(10, 20, 521, 91))
        self.mainContainer.setMinimumSize(QSize(400, 70))
        self.mainContainer.setMaximumSize(QSize(800, 800))
        self.mainContainer.setAutoFillBackground(True)
        self.verticalLayout = QVBoxLayout(self.mainContainer)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.btnLoadCsv = QPushButton(self.mainContainer)
        self.btnLoadCsv.setObjectName(u"btnLoadCsv")
        self.btnLoadCsv.setMinimumSize(QSize(50, 50))
        self.btnLoadCsv.setMaximumSize(QSize(70, 40))

        self.horizontalLayout.addWidget(self.btnLoadCsv)

        self.btnExport = QPushButton(self.mainContainer)
        self.btnExport.setObjectName(u"btnExport")
        self.btnExport.setMinimumSize(QSize(50, 50))
        self.btnExport.setMaximumSize(QSize(70, 40))

        self.horizontalLayout.addWidget(self.btnExport)

        self.btnCheck = QPushButton(self.mainContainer)
        self.btnCheck.setObjectName(u"btnCheck")
        self.btnCheck.setMinimumSize(QSize(50, 50))
        self.btnCheck.setMaximumSize(QSize(70, 40))

        self.horizontalLayout.addWidget(self.btnCheck)

        self.comboMode = QComboBox(self.mainContainer)
        self.comboMode.addItem("")
        self.comboMode.addItem("")
        self.comboMode.addItem("")
        self.comboMode.setObjectName(u"comboMode")
        self.comboMode.setMinimumSize(QSize(160, 35))
        self.comboMode.setMaximumSize(QSize(170, 36))
        self.comboMode.setStyleSheet(u"background-color: rgb(170, 255, 255);")

        self.horizontalLayout.addWidget(self.comboMode)


        self.verticalLayout_3.addLayout(self.horizontalLayout)


        self.verticalLayout.addLayout(self.verticalLayout_3)

        self.widget = QWidget(dialogMain)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(-10, 120, 881, 441))
        self.widget.setMinimumSize(QSize(54, 55))
        self.widget.setMaximumSize(QSize(900, 700))
        self.widget.setLayoutDirection(Qt.LeftToRight)
        self.widget.setStyleSheet(u"background-color: rgb(170, 255, 127);")
        self.groupBoxSource = QGroupBox(self.widget)
        self.groupBoxSource.setObjectName(u"groupBoxSource")
        self.groupBoxSource.setGeometry(QRect(20, 10, 841, 441))
        self.groupBoxSource.setMinimumSize(QSize(0, 250))
        self.verticalLayoutWidget = QWidget(self.groupBoxSource)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 10, 821, 411))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tableRequests = QTableWidget(self.verticalLayoutWidget)
        self.tableRequests.setObjectName(u"tableRequests")
        self.tableRequests.setStyleSheet(u"background-color: rgb(0, 85, 255);")
        self.tableRequests.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableRequests.setAlternatingRowColors(True)
        self.tableRequests.setSelectionBehavior(QAbstractItemView.SelectRows)

        self.verticalLayout_2.addWidget(self.tableRequests)

        self.labelStatus = QLabel(dialogMain)
        self.labelStatus.setObjectName(u"labelStatus")
        self.labelStatus.setGeometry(QRect(20, 570, 621, 20))

        self.retranslateUi(dialogMain)

        QMetaObject.connectSlotsByName(dialogMain)
    # setupUi

    def retranslateUi(self, dialogMain):
        dialogMain.setWindowTitle(QCoreApplication.translate("dialogMain", u"\u041f\u0440\u043e\u0432\u0435\u0440\u043a\u0430 \u043d\u0430 \u0434\u0443\u0431\u043b\u0438", None))
        self.btnLoadCsv.setText(QCoreApplication.translate("dialogMain", u"\u0417\u0430\u043a\u0440\u0443\u0437\u043a\u0430 CSV", None))
        self.btnExport.setText(QCoreApplication.translate("dialogMain", u"\u042d\u043a\u0441\u043f\u043e\u0440\u0442 ", None))
        self.btnCheck.setText(QCoreApplication.translate("dialogMain", u"\u041f\u043e\u0438\u0441\u043a", None))
        self.comboMode.setItemText(0, QCoreApplication.translate("dialogMain", u"\u041f\u043e\u0432\u0442\u043e\u0440\u044b", None))
        self.comboMode.setItemText(1, QCoreApplication.translate("dialogMain", u"\u0413\u0440\u0430\u0436\u0434\u0430\u043d\u0438", None))
        self.comboMode.setItemText(2, QCoreApplication.translate("dialogMain", u"\u0410\u0434\u0440\u0435\u0441\u0430", None))

        self.groupBoxSource.setTitle("")
        self.labelStatus.setText(QCoreApplication.translate("dialogMain", u"\u041d\u0435\u0442 \u0444\u0430\u0439\u043b\u0430 \u0441 \u0434\u0430\u043d\u043d\u044b\u043c\u0438", None))
    # retranslateUi

