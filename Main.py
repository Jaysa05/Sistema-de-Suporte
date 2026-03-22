import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QTextEdit, QComboBox, QPushButton, 
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QFrame,
    QAbstractItemView, QDialog
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor
from database_suporte import BancoSuporte

class MainWindow(QMainWindow):
        def __init__(self):
                super().__init__()

                self.banco = BancoSuporte()
                self.init_ui()

        def init_ui(self):
                self.setWindowTitle("Sistema de Suporte")
                self.resize(600, 400)
                self.setMinimumSize(900,600)

                self.setStyleSheet("""
                       QWidget {
                                background-color: #1a1a2e;
                                color: #e0e0e0;
                                font-family: "Segoe UI", Arial, sans-serif;
                                }
                        QLabel{
                                font-size: 14px;
                                font-weight: 500;
                                margin-top: 5px;          
                        }
                        
                        QLabel#title{
                                font-size:28px;
                                font-weight: bold;
                                color: #00d2ff;
                                padding: 5px 0px;
                                        
                        }
                        
                        QLabel#subtitle{
                                font-size: 14px;
                                color:#8b8b99;
                                margin-bottom:20px;
                        }
                                        
                        QLineEdit, QComboBox, QTextEdit{
                                background: #162447;
                                border: 1px solid #1f4068;
                                border-radius:6px;
                                padding: 10px;
                                font-size: 14px;
                                color:white;    
                        }
                        
                        QLineEdit:focus, QComboBox:focus, QTextEdit:focus{
                                border: 2px solid #00d2ff;
                                background-color: #1b2a4e;
                                
                        }
                                        
                        QPushButton{
                                background-color: #0f3460;
                                border: 1px solid #1a1a2e;
                                border-radius: 6px;
                                padding: 10px;
                                font-weight: bold;
                                font-size: 13px;
                                color:#ffffff;
                                        
                        }
                                        
                        QPushButton:hover {
                                background-color: #00d2ff;
                                color: #1a1a2e;
                        }
                                        
                        QPushButton#btnExcluir{
                                background-color:  #e94560;
                                border: none;      
                        }
                                        
                        QPushButton#btnExcluir:hover{
                                background-color: #00d2ff;
                                color: white;
                        }
                                        
                        QPushButton#btnSalvar {
                                background-color: #17b978;
                                font-size: 15px;      
                        }
                                        
                        QPushButton#btnSalvar:hover{
                                background-color : #20e296;
                                color: #1a1a2e;    
                        }
                                   
                        QPushButton#btnAtualizar {
                                background-color: red;
                                }

                        QPushButton#btnAtualizar:hover {
                                background-color: #ffb347;
                                color: #1a1a2e;
                                }
                                        
                        QTableWidget{
                                background-color: #162447;
                                gridline-color: #1f4068;
                                border: none;
                                border-radius: 8px;
                                font-size: 13px;    
                        }
                                        
                        QTableWidget::item{
                                padding:5px;       
                        }
                                        
                        QHeaderView::section{
                                background-color: #0f3460;
                                color: white;
                                font-weight: bold;
                                padding: 8px;
                                border: none;
                                border-right: 1px solid #1a1a2e;
                                        
                        }
                                        
                        QScrollBar:vertical{
                                border: none;
                                background: #1a1a2e;
                                width: 14px;
                                margin: 0px 0px 0px 0px;    
                        }
                                        
                        QScrollBar::handle:vertical{
                                        background: #00d2ff;
                                        min-height: 20px;
                                        border-radius: 7px;
                        }
                                        
                                
                                
                        """)

                centralWidget = QWidget()
                self.setCentralWidget(centralWidget)
                main_layout = QHBoxLayout(centralWidget)
                main_layout.setSpacing(20)
                main_layout.setContentsMargins(20, 20, 20, 20)

                #----Painel esquerdo: formulário---#
                left_painel = QFrame()
                left_painel.setFixedWidth(400)
                left_layout= QVBoxLayout(left_painel)
                left_layout.setContentsMargins(10,10,10,10)
                left_layout.setSpacing(12)

                title_label = QLabel("⚡Sistema de Suporte")
                title_label.setObjectName("title")
                title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                
                subtitle_label = QLabel("Gerenciamento de Suporte")
                subtitle_label.setObjectName("subtitle")
                subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

                left_layout.addWidget(title_label)
                left_layout.addWidget(subtitle_label)

                #---Campos de entrada---#

                self.input_cliente = QLineEdit()
                self.input_cliente.setPlaceholderText("Ex: Rafael Silva")

                self.input_equipamento = QLineEdit()
                self.input_equipamento.setPlaceholderText("Ex:Notebook ASUS")

                self.input_problema = QTextEdit()
                self.input_problema.setPlaceholderText("Descreva o problema detalhadamente")
                self.input_problema.setMaximumHeight(180)

                left_layout.addWidget(QLabel("Nome do Cliente *"))
                left_layout.addWidget(self.input_cliente)

                left_layout.addWidget(QLabel("Equipamento Defeituoso *"))
                left_layout.addWidget(self.input_equipamento)

                left_layout.addWidget(QLabel("Descrição do Problema *"))
                left_layout.addWidget(self.input_problema)

                #----Botão salvar----#

                self.btn_salvar = QPushButton("🚀 ABRIR NOVO TICKET")
                self.btn_salvar.setObjectName("btnSalvar")
                self.btn_salvar.setFixedHeight(50)
                self.btn_salvar.setCursor(Qt.PointingHandCursor)
                self.btn_salvar.clicked.connect(self.abrir_chamado)
                left_layout.addWidget(self.btn_salvar)
                left_layout.addStretch()

                #----Painel direito---#
                right_painel = QFrame()
                right_layout = QVBoxLayout(right_painel)
                right_layout.setContentsMargins(10, 10, 10, 10)
                right_layout.setSpacing(15)

                header_layout = QHBoxLayout()
                tabela_titulo = QLabel("📋 Chamados Abertos")
                tabela_titulo.setFont(QFont("Arial", 16, QFont.Bold))
                header_layout.addWidget(tabela_titulo)

                # Funcionalidade Diferencial: Barra de Busca
                self.input_busca = QLineEdit()
                self.input_busca.setPlaceholderText("🔍 Buscar cliente...")
                self.input_busca.setFixedWidth(250)
                self.input_busca.textChanged.connect(self.buscar_chamado)
                header_layout.addWidget(self.input_busca, alignment=Qt.AlignRight)

                right_layout.addLayout(header_layout)


                #------Tabela Visual----#
                self.tabela = QTableWidget()
                self.tabela.setColumnCount(5)
                self.tabela.setHorizontalHeaderLabels(["ID", "Cliente", "Equipamento", "Problema", "Status"])
                self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
                self.tabela.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
                self.tabela.setSelectionBehavior(QAbstractItemView.SelectRows)
                self.tabela.setEditTriggers(QAbstractItemView.NoEditTriggers)
                self.tabela.setAlternatingRowColors(True)

                self.tabela.verticalHeader().setVisible(False)
                self.tabela.setShowGrid(False)
                right_layout.addWidget(self.tabela)



                #----Botões de ação da parte inferior do lado direito----#

                acoes_layout = QHBoxLayout()
                acoes_layout.setSpacing(15)

                self.btn_ver_detalhes = QPushButton("📖 Abrir Ticket")
                self.btn_ver_detalhes.setCursor(Qt.PointingHandCursor)
                self.btn_ver_detalhes.setFixedHeight(45)
                self.btn_ver_detalhes.setStyleSheet("""
                        QPushButton{
                                background-color: #2a3eb1;
                                color: white;
                                border-radius: 6px;
                                font-size: 13px;
                                font-weight: bold;
                                padding: 10px;
                }
                        QPushButton:hover{
                                background-color: #00d2ff;
                }
                
        """ )

                self.btn_ver_detalhes.clicked.connect(self.ver_detalhes_ticket)

                self.btn_atualizar = QPushButton("🔄 Avançar Status")
                self.btn_atualizar.setCursor(Qt.PointingHandCursor)
                self.btn_atualizar.setFixedHeight(45)
                self.btn_atualizar.clicked.connect(self.atualizar_status)
                
                self.btn_excluir = QPushButton("🗑 Excluir Ticket")
                self.btn_excluir.setObjectName("btnExcluir")
                self.btn_excluir.setCursor(Qt.PointingHandCursor)
                self.btn_excluir.setFixedHeight(45)
                self.btn_excluir.clicked.connect(self.excluir_chamado)

                acoes_layout.addWidget(self.btn_ver_detalhes)
                acoes_layout.addWidget(self.btn_atualizar)
                acoes_layout.addWidget(self.btn_excluir)

                right_layout.addLayout(acoes_layout)
        #---- Adiciona a funcionalidade de duplo clique na tabela---#
                self.tabela.cellDoubleClicked.connect(self.ver_detalhes_via_tabela)

        # -----Adiciona Painéis à Janela Principal----#

                main_layout.addWidget(left_painel)
                main_layout.addWidget(right_painel)
        # ----Carrega dados do banco ao iniciar----#
                self.carregar_dados()


        def carregar_dados(self, dados=None):
                self.tabela.setRowCount(0)
                registros = dados if dados is not None else self.banco.listar_todos()

                for row_index, row_data in enumerate(registros):
                        self.tabela.insertRow(row_index)

                        for col_index, cell_data in enumerate(row_data):
                                item = QTableWidgetItem(str(cell_data))
                                self.tabela.setItem(row_index, col_index, item)

        # ------ centraliza ------ #
                                if col_index in (0, 4):
                                        item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                                else:
                                        item.setTextAlignment(
                                        Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)

        # ----- cores baseadas no status ----- #
                                if col_index == 4:
                                        font = QFont()
                                        font.setBold(True)
                                        item.setFont(font)

                                        if cell_data == "Pendente":
                                                item.setForeground(QColor("#ff5c77"))

                                        elif cell_data == "Em Andamento":
                                                item.setForeground(QColor("#00d2ff"))

                                        elif cell_data == "Concluído":
                                                item.setForeground(QColor("#2ecc71"))


        def abrir_chamado(self):
                cliente = self.input_cliente.text()
                equip = self.input_equipamento.text()
                problema = self.input_problema.toPlainText()

                if not cliente or not equip or not problema:
                       QMessageBox.warning(self, "Campo(s) incompleto(s)", "Por favor, preencha todos os campos antes de abrir o Chamado.")
                       return
                
                self.banco.abrir_ticket(cliente, equip, problema, "Pendente")
                self.carregar_dados()

#----------Limpando os campos e dando a mensagem de sucesso -----#

                self.input_cliente.clear()
                self.input_equipamento.clear()
                self.input_problema.clear()

                QMessageBox.information(self, "Chamado Criado", "O Suporte foi registrado com sucesso e já está visível no painel!")

        def ver_detalhes_ticket(self):
                linha_selecionada = self.tabela.currentRow()
                if linha_selecionada < 0:
                        QMessageBox.warning(self, "Nenhum Selecionado", "Selecione um ticket na tabela clicando sobre ele primeiro.")
                        return
                self.mostrar_mensagem_detalhes(linha_selecionada)

        
        def ver_detalhes_via_tabela(self, row, col):
               self.mostrar_mensagem_detalhes(row)

        def mostrar_mensagem_detalhes(self, row):
                id_ticket = self.tabela.item(row, 0).text()
                cliente = self.tabela.item(row,1).text()
                equip = self.tabela.item(row,2).text()
                problema = self.tabela.item(row,3).text()
                status = self.tabela.item(row,4).text()

                dialog = QDialog(self)
                dialog.setWindowTitle(f"Ticket #{id_ticket}")
                dialog.setMinimumSize(400, 400)
                
                layout = QVBoxLayout(dialog)
                
                info_label = QLabel(f"<b>ID:</b> {id_ticket}<br><b>Cliente:</b> {cliente}<br><b>Equipamento:</b> {equip}<br><b>Status:</b> {status}")
                layout.addWidget(info_label)
                
                layout.addWidget(QLabel("<b>Problema Relatado:</b>"))
                
                texto_problema = QTextEdit()
                texto_problema.setReadOnly(True)
                texto_problema.setText(problema)
                layout.addWidget(texto_problema)
                
                btn_fechar = QPushButton("Fechar")
                btn_fechar.setCursor(Qt.PointingHandCursor)
                btn_fechar.clicked.connect(dialog.accept)
                layout.addWidget(btn_fechar)

                
 #---- Manter o mesmo QSS da aplicação para a caixa de mensagem------#
                dialog.setStyleSheet("""
                        QDialog{
                                background-color:#1a1a2e;
                        }
                                  
                        QLabel{
                               color: #e0e0e0;
                               font-size: 14px;
                                color: #e0e0e0;
                        }
                                
                                  
                        QPushButton{
                                background-color: #0f3460;
                                color: white;
                                border-radius: 4px;
                                padding: 6px 12px;                  
                        }
                                  
                        QPushButton:hover{
                                background-color: #00d2ff;
                                color: #1a1a2e;
                        }
                """)

                dialog.exec()
        def atualizar_status(self):
                linha_selecionada = self.tabela.currentRow()
                if linha_selecionada < 0:
                       QMessageBox.warning(self, "Nenhum item selecionado", "Selecione um ticket na tabela clicando sobre ele primeiro.")
                       return
                id_ticket = self.tabela.item(linha_selecionada, 0).text()
                status_atual = self.tabela.item(linha_selecionada, 4).text()

                if status_atual == "Pendente":
                       novo_status = "Em Andamento"
                elif status_atual == "Em Andamento":
                       novo_status = "Concluído"

                else:
                       novo_status = "Pendente"

                self.banco.atualizar_status(id_ticket, novo_status)
                self.carregar_dados()
        
        def excluir_chamado(self):
                linha_selecionada = self.tabela.currentRow()
                if linha_selecionada < 0:
                       QMessageBox.warning(self, "Nenhum item selecionado", "Selecione um ticket para exclusão.")
                       return
                
                id_ticket = self.tabela.item(linha_selecionada, 0).text()
                nome = self.tabela.item(linha_selecionada, 1).text()

                resposta = QMessageBox.question(self, "Exclusão irreversível", f"Tem certeza que deseja excluir o ticket do(a) {nome}? \nAção não pode ser desfeita.",
                                                QMessageBox.Yes | QMessageBox.No)
                
                if resposta == QMessageBox.Yes:
                       self.banco.deletar_ticket(id_ticket)
                       self.carregar_dados()
        
        def buscar_chamado(self):
                termo = self.input_busca.text().strip()
                if termo:
                        dados = self.banco.buscar_por_cliente(termo)
                        self.carregar_dados(dados)
                else:
                        self.carregar_dados()

if __name__ == "__main__":
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec())



