from tkinter import Frame,Menu


class View(Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.controller = None
        self.parent=parent

    def set_controller(self, controller):
        self.controller = controller
        self.__set_menuBar()
    
    def __set_menuBar(self):
        menuBar=Menu(self.parent)
        menufile= Menu(menuBar, tearoff = 0)
        menuedit= Menu(menuBar, tearoff = 0)
        menuview= Menu(menuBar, tearoff = 0)
        menuBar.add_cascade(label='file',menu=menufile)
        menuBar.add_cascade(label='edit',menu=menuedit)
        menuBar.add_cascade(label='view',menu=menuview)
        menufile.add_command(label="open", command = self.controller.open_file_explorer)
        menufile.add_command(label="export", command = self.controller.save_file)


        self.parent.config(menu=menuBar)
