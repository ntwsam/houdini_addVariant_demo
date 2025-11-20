#coding: utf-8

try:
    from PySide6.QtCore import *
    from PySide6.QtGui import *
    from PySide6.QtWidgets import *
except:
    # If can't use PySide6 use PySide2 instead
    from PySide2.QtCore import * # type: ignore
    from PySide2.QtGui import * # type: ignore
    from PySide2.QtWidgets import * # type: ignore

import hou # type: ignore
import os

base_dir = os.path.dirname(__file__)

# --- Picture ---
app_icon = os.path.join(base_dir,"image/albums.png").replace("\\","/")
close_icon = os.path.join(base_dir,"image/circle_close.png").replace("\\","/")
close_hover_icon = os.path.join(base_dir,"image/circle_close_hover.png").replace("\\","/")
minimize_icon = os.path.join(base_dir,"image/circle_minimize.png").replace("\\","/")
minimize_hover_icon = os.path.join(base_dir,"image/circle_minimize_hover.png").replace("\\","/")

class HoverIconButton(QPushButton):
    def __init__(self,normal,hover):
        super().__init__()
        normal_pic = QPixmap(normal).scaled(15,15,Qt.KeepAspectRatioByExpanding)
        self.normal_icon = QIcon(normal_pic)
        hover_pic = QPixmap(hover).scaled(15,15,Qt.KeepAspectRatioByExpanding)
        self.hover_icon = QIcon(hover_pic)

        self.setIcon(self.normal_icon)

    def enterEvent(self,event):
        self.setIcon(self.hover_icon)
        super().enterEvent(event)

    def leaveEvent(self,event):
        self.setIcon(self.normal_icon)
        super().leaveEvent(event)

class MainUI(QDialog):
    def __init__(self,parent=hou.qt.mainWindow()):
        super(self.__class__,self).__init__(parent)

        # --- Setting UI ---
        self.resize(600,300)
        self.setWindowIcon(QIcon(app_icon))
        self.setWindowTitle("Primitive Variant Manager")
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # --- Call ---
        self.widget()
        self.layout()
        self.connect()

    def widget(self):
        # --- CSS ---
        css_dialog_no_border 	= 	"""
									#Dialog,#Prim,#Info,#Usd,#Variant,#Add{
                                    background:rgba(0,0,0,0);
									border:none;
									border-radius:10px;
                                    }
									"""

        css_top_bar_dialog 		= 	"""
									#TopBar{
                                    background:rgb(27,29,35);
									color:rgb(148,154,167);
									border-top:none;
									border-bottom:2px solid#343B4B;
									border-top-left-radius:10px;
									border-top-right-radius:10px;
									border-bottom-left-radius:0px;
									border-bottom-right-radius:0px;
                                    }
									"""
        
        css_no_bg_button		=	"""
                                    QPushButton{
                                    background:none;
                                    border:none;
                                    };
									"""
        
        css_content_area        =   """
                                    #Content{
                                    background:rgb(49,54,66);
                                    border:none;
                                    border-top-left-radius:0px;
									border-top-right-radius:0px;
									border-bottom-left-radius:10px;
									border-bottom-right-radius:10px;
                                    }                                
                                    """
        
        css_app_name_label   	=	"""
									QLabel{background:none;
									font:bold;
									color:rgb(148,154,167);
									border:none;}
									"""
        
        css_button              =   """
                                    QPushButton{
                                    background:rgb(27,29,35);
                                    color:rgb(148,154,167);
                                    border: 1px solid#949aa7;
                                    border-radius:10px;
                                    }
                                    QPushButton:hover{
                                    background:rgb(97,97,97);
                                    color:rgb(20,20,20);
                                    border:1px solid#141414;
                                    }
                                    """

        # --- Main ---
        self.dialog = QWidget()
        self.dialog.setObjectName("Dialog")
        self.dialog.setStyleSheet(css_dialog_no_border)

        # --- Top Bar ---
        self.top_dialog = QWidget()
        self.top_dialog.setObjectName("TopBar")
        self.top_dialog.setMaximumHeight(30)
        self.top_dialog.setMinimumHeight(30)
        self.top_dialog.setStyleSheet(css_top_bar_dialog)

        # Icon
        self.app_icon = QLabel()
        self.app_icon_pixmap = QPixmap(app_icon)
        self.app_icon.setPixmap(self.app_icon_pixmap.scaled(15,15,Qt.KeepAspectRatioByExpanding))

        # Title
        self.app_name = QLabel("Primitive Variant Manager")
        self.app_name.setStyleSheet(css_app_name_label)

        # Minize Button
        self.minimize_button = HoverIconButton(minimize_icon,minimize_hover_icon)
        self.minimize_button.setFixedSize(22,22)
        self.minimize_button.setStyleSheet(css_no_bg_button)

        # Close Button
        self.close_button = HoverIconButton(close_icon,close_hover_icon)
        self.close_button.setFixedSize(22,22)
        self.close_button.setStyleSheet(css_no_bg_button)

        # --- Content Area ---
        self.content_dialog = QWidget()
        self.content_dialog.setObjectName("Content")
        self.content_dialog.setStyleSheet(css_content_area)

        # Prim Group
        self.prim_dialog = QWidget()
        self.prim_dialog.setObjectName("Prim")
        self.prim_label = QLabel("Prim:")
        self.prim_lineEdit = QLineEdit()
        self.prim_button = QPushButton("Fill from selected")
        self.prim_button.setStyleSheet(css_button)

        # --- Group Box ---
        self.info_label = QLabel("Variant Info")
        self.info_dialog = QWidget()
        self.info_dialog.setObjectName("Info")
        self.info_grpBox = QGroupBox()

        # USD Group
        self.usd_dialog = QWidget()
        self.usd_dialog.setObjectName("Usd")
        self.usd_label = QLabel("USD file path:")
        self.usd_lineEdit = QLineEdit()
        self.usd_button = QPushButton("Browse...")
        self.usd_button.setStyleSheet(css_button)

        # Variant Group
        self.variant_dialog = QWidget()
        self.variant_dialog.setObjectName("Variant")
        self.variant_label = QLabel("Variant Name:")
        self.variant_lineEdit = QLineEdit()

        # Add Button
        self.add_dialog = QWidget()
        self.add_dialog.setObjectName("Add")
        self.add_button = QPushButton("Add Variant to selected Prim")
        self.add_button.setStyleSheet(css_button)

    def layout(self):
         # --- Top Layout ---
        self.top_layout = QHBoxLayout(self.top_dialog)
        self.top_layout.setContentsMargins(10,5,10,5)
        self.top_layout.setSpacing(0)
        self.top_layout.setAlignment(Qt.AlignCenter)
        self.top_layout.setAlignment(Qt.AlignVCenter)
        self.top_layout.addWidget(self.app_icon)
        self.top_layout.addStretch(1)
        self.top_layout.addWidget(self.app_name)
        self.top_layout.addStretch(1)
        self.top_layout.addWidget(self.minimize_button)
        self.top_layout.addWidget(self.close_button)

        # --- Prim Layout ---
        self.prim_layout = QHBoxLayout(self.prim_dialog)
        self.prim_layout.setSpacing(10)
        self.prim_layout.addWidget(self.prim_label)
        self.prim_layout.addWidget(self.prim_lineEdit)
        self.prim_layout.addWidget(self.prim_button)

        # --- Info Group Box Layout ---
        # USD Layout
        self.usd_layout = QHBoxLayout(self.usd_dialog)
        self.usd_layout.setSpacing(10)
        self.usd_layout.addWidget(self.usd_label)
        self.usd_layout.addWidget(self.usd_lineEdit)
        self.usd_layout.addWidget(self.usd_button)

        # Variant Layout
        self.variant_layout = QHBoxLayout(self.variant_dialog)
        self.variant_layout.setSpacing(10)
        self.variant_layout.setAlignment(Qt.AlignLeft)
        self.variant_layout.addWidget(self.variant_label)
        self.variant_layout.addWidget(self.variant_lineEdit)

        # Inner Group Box
        self.info_layout = QVBoxLayout(self.info_grpBox)
        self.info_layout.addWidget(self.usd_dialog)
        self.info_layout.addWidget(self.variant_dialog)
        self.info_layout.addStretch(1)

        # Group Box Layout
        self.group_layout = QVBoxLayout(self.info_dialog)
        self.group_layout.addWidget(self.info_label)
        self.group_layout.addWidget(self.info_grpBox)

        # --- Add Button Layout ---
        self.add_layout = QHBoxLayout(self.add_dialog)
        self.add_layout.setAlignment(Qt.AlignCenter)
        self.add_layout.addWidget(self.add_button)

        # --- Container Layout ---
        self.content_layout = QVBoxLayout(self.content_dialog)
        self.content_layout.setSpacing(5)
        self.content_layout.addWidget(self.prim_dialog)
        self.content_layout.addWidget(self.info_dialog)
        self.content_layout.addWidget(self.add_dialog)

        # --- Main Layout ---
        self.main_layout = QVBoxLayout(self.dialog)
        self.main_layout.setContentsMargins(0,0,0,0)
        self.main_layout.setSpacing(0)
        self.main_layout.addWidget(self.top_dialog)
        self.main_layout.addWidget(self.content_dialog)

        # --- Window Layout ---
        self.panel = QVBoxLayout(self)
        self.panel.setContentsMargins(0,0,0,0)
        self.panel.addWidget(self.dialog)

    def connect(self):
        self.minimize_button.clicked.connect(self.showMinimized)
        self.close_button.clicked.connect(self.close)

        self.usd_button.clicked.connect(self.select_file)
        self.prim_button.clicked.connect(self.select_hou)
        self.add_button.clicked.connect(self.add_variant)
    
    # --- ESC Event ---
    def keyPressEvent(self,event):
        if event.key() == Qt.Key_Escape:
            event.ignore()
        else:
            super().keyPressEvent(event)

    # --- Move Event ---
    def mousePressEvent(self,event):
        if event.button() == Qt.LeftButton:
            self.moving = True
            try: 
                self.offset = event.position().toPoint()
            except: 
                self.offset = event.pos()

    def mouseMoveEvent(self,event):
        try:
            if self.moving:
                try:
                    self.move(event.globalPosition().toPoint()-self.offset)
                except:
                    self.move(event.globalPos()-self.offset)
        except:
            pass
        
    def mouseReleaseEvent(self,event):
        if event.button() == Qt.LeftButton:
            self.moving = False

    # --- Change Event ---
    def changeEvent(self,event):
        if event.type() == QEvent.WindowStateChange:
            if self.windowState() & Qt.WindowMinimized:
                self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint | Qt.WindowCloseButtonHint)
                self.setAttribute(Qt.WA_TranslucentBackground, False)
                self.show()
            elif event.oldState() & Qt.WindowMinimized:
                self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
                self.setAttribute(Qt.WA_TranslucentBackground, True)
                self.show()
        super().changeEvent(event)

    # --- File Dialog ---
    def select_file(self):
        file_dialog = QFileDialog()
        file_dialog.setFileMode(QFileDialog.FileMode.ExistingFile)
        file_dialog.setViewMode(QFileDialog.ViewMode.Detail)
        filter = "USD Files (*.usd *.usda *.usdc)"
        path,_ = file_dialog.getOpenFileName(self,"Select file","",filter)
        if path:
            self.usd_lineEdit.setText(path)

    # --- Hou Command ---
    # Get Selected Node
    def select_hou(self):
        selected = hou.selectedItems()[0]
        path = selected.path()
        self.prim_lineEdit.setText(path)

    # Get All Outputs
    def get_all_outputs(self,node_path):
        outputs = []
        node = hou.node(node_path)
        for out in node.outputs():
            out_path = out.path()
            outputs.append(out_path)
            outputs.extend(self.get_all_outputs(out_path))
        return outputs
    
    # Check Exists Add Variant
    def check_variant(self,node_path):
        variant = ""
        if node_path:
            outputs = self.get_all_outputs(node_path)
            for out in outputs:
                out_node = hou.node(out)
                if out_node.type().name() == "addvariant":
                    variant = hou.node(out_node.path())
        else:
            print ("no Prim")
        return variant

    # Add Variant
    def add_variant(self):
        prim = self.prim_lineEdit.text()
        usd_path = self.usd_lineEdit.text()
        name = self.variant_lineEdit.text()

        if prim and usd_path and name is not None:
            node = hou.node(prim)
            node_path = node.path()
            if node:
                stage = node.parent()
                var = self.check_variant(node_path)
                if not var:
                    # If not have addVariant will create new addVariant
                    config_node = stage.createNode("configureprimitive", "default")
                    config_node.setInput(0,node)
                    config_node.parm("specifier").set("over")
                    config_node.parm("setspecifier").set(True)
                    var = stage.createNode("addvariant")
                    var.setInput(1,config_node)
                    var.parm("primkind").set("component")
                    
                var_inputs = var.inputs()[1:]   
                count = len(var_inputs)
                prim_path = node.evalParm("primpath1")
                new_ref = stage.createNode("reference")
                new_ref.parm("primpath1").set(prim_path)
                new_ref.parm("filepath1").set(usd_path)
                new_config_node = stage.createNode("configureprimitive", name)
                new_config_node.setInput(0,new_ref)
                new_config_node.parm("specifier").set("over")
                new_config_node.parm("setspecifier").set(True)
                var.setInput(count+1,new_config_node)

for w in QApplication.allWidgets():
    if isinstance(w, QDialog) and w.windowTitle() == "Primitive Variant Manager":
        w.close()
        w.deleteLater()

window = MainUI()
window.show()