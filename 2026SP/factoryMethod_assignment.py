from abc import ABC, abstractmethod

# ===================== defing product interface

class Document(ABC):
    @abstractmethod
    def open(self):
        pass
    
    @abstractmethod
    def save(self):
        pass

#============================ implement concret products

class WordDocument(Document):
    def open(self):
        print("Opening Word document...")
    
    def save(self):
        print("Saving Word document...")

class PdfDocument(Document):
    def open(self):
        print("Opening PDF document...")
    
    def save(self):
        print("Saving PDF document...")

class ExcelDocument(Document):
    def open(self):
        print('Opening Excel document...')
    
    def save(self):
        print('Saving Excel document...')
        
class NotepadDocument(Document):
    def open(self):
        print('Opening Notepad document...')
    
    def save(self):
        print('Saving Notepad document...')

# ========================= create abstract document editor

class DocumentEditor(ABC):
    @abstractmethod
    def create_document(self) -> Document:
        """Factory method: Subclasses must implement this to create a Document."""
        pass
    
    def edit_document(self):
        """Client method that uses the factory method to create and work with a Document."""
        document = self.create_document()
        document.open()
        document.save()
        

class WordEditor(DocumentEditor):
    def create_document(self) -> Document:
        return WordDocument()

class PdfEditor(DocumentEditor):
    def create_document(self) -> Document:
        return PdfDocument()
    
class ExcelEditor(DocumentEditor):
    def create_document(self) -> Document:
        return ExcelDocument()
    
class NotepadEditor(DocumentEditor):
    def create_document(self) -> Document:
        return NotepadDocument()


# =============================== main()    

def main():
    while True:
        
        editor_type = input("\nEnter editor type (word OR pdf OR exce OR notepad ): ").lower()
        
        # Choose the appropriate editor (Concrete Creator)
        if editor_type == "word":
            editor = WordEditor()
        elif editor_type == "pdf":
            editor = PdfEditor()
        elif editor_type == 'excel':
            editor=ExcelEditor()
        elif editor_type == 'notepad':
            editor=NotepadEditor()
        
        else:
            raise ValueError("Unsupported editor type")
        
        # Edit the document (client doesn't directly create the Document!)
        editor.edit_document()
        
        again=input(f'\nRun program again?   1=yes  or ENTER to stop ')
        if len(again)==0:
            break

if __name__ == "__main__":
    main()