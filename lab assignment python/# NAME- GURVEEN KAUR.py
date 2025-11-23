# NAME- GURVEEN KAUR
# COURSE- B.TECH (DATA SCIENCE)
# ROLL NO. - 2501420062
# SUBJECT - PYTHON 
# L A B    A S S I G N M E N T   3 

# TASK - 1 (book class degine )
class book:
    def __init__(self,title,author,isbn):
         self.title = title
         self.author = author
         self.isbn = isbn
         self.status = "available"
    def issue(self):
         if self.status == "available":
            self.status = "issued"
            print("book issued successfully!")
         else:
             print("book is alredy issued. ")
             def return_book(self):
                 if self.status == "issued":
                     self.status = "available"
                     print("book returned successfully!")
                 else: 
                     print("this book was not issued.")
                     def is_available(self):
                         return self.status == "available"

# TASK-2 (inventory manager create a libbrary inventory class:)
class book:
    def __init__(self , title, author, isbn):
        return f"{self.title}|{self.author}|{self.isbn}|{self.status}"
class libraryinventory:
    def __init__(self):
        self.book = []
    def add_book(self, book):
        self.book.append(book)
        print("book added to inventory.")
        def search_by_title(self,table):
            for b in self.book:
                if b.title.lower()== title.lower():
                    return b 
                return None
            def search_by_isbn(self, isbn):
                for b in self .book:
                    if b.title.lower()==title.lower():
                        return b 
                    return None
                def search_by_isbn(self):
                    if not self.books:
                        print("no books available in liberary.")
                    else:
                        for b in self .book:
                            print(b)

#TASK-3 (file presistence save and load the book catalog from a text file/CSV or JSON file.)
import json
class book:
    def __init__(self,title,author,isbn,status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status
    def to_dict(self):
        return {"title":self.title,"author":self.author,"isbn":self.isbn,"status":self.status}
    # save to JSON file
    def save_to_file(self,filename="library.json"):
         try:
            data = [b.to_dict()for b in self.books]
            with open(filename, "w" )as f:
                json.dump(data, f, indent=4)
                print("books saved successfully.")
            except Exception as e:
print ("error saving file:"e)
#TASK-4 (menu-driven command line interface provide an interactive CLI:)
import json
class book:
    def __init__(self,title,author,isbn,status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status
    def to_dict(self):
        return{"title":self.title,"author":self.author,"isbn":self.isbn,"status":self.status}
 #TASK-5(exception handing and logging)
    import logging
    logging.basiconfig(filename="liberary.log",level=logging.INFO)
    book=[]
    def save():
        try:
            f = open("liberary.txt","w")
            f.write(",".join(b)+"\n")
            logging.info("books saved.")
        except:
            logging.error("save error!")
        finally:
            try: f.close()
            except:pass
    def load():
        try:
            f = open("library.txt","r")
            for line in f:
                books.append(line.strip().split(","))
                logging.info("books loaded,")
        except filenotfounderror:
            logging.error("file missing!")
        except:
            logging.error("load error!")
        finally:
            logging.error("load error!")
    except:pass
load()
while true:
    print("1.add 2.view 3.exit")
    ch = input("choice:")
    if ch == "1":
        title = input("title:")
        author = input("author:")
        isbn = input("ISBN:")
        books,append([title,author,isbn])
        logging.info("book added.")
        saved()
        print("added.\n")
    elif ch == "2":
        for b in books:print("|".join(b))
        print()if books else print("no books.\n")
    elif ch == "3":
        print("bye!")
        break
    else:
        print("invalid choice.\n")
    except exception as e:
logging.error("running reeor"print("something went wrong.\n"))






                    

    

                 
