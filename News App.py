

import requests
import tkinter as tk


root=tk.Tk()
root.configure(bg="lightblue")
lable=tk.Label(root,text='___________________WELCOME ARBAJ NEWS CHENNAL_________________',font=("Verdana", 12, "bold"),bg='black',fg='white')
lable.pack()

lable=tk.Label(root,text='TOP 5 LATEST US NEWS',font=("Verdana", 12, "bold"),bg='darkgray',fg='white')
lable.pack(pady=5)


l=tk.Label(root,text='Enter News Category')
l.pack()
entry = tk.Entry(root,width=30)
entry.pack(pady=40)

def show_name():
   n = entry.get()
   news=n
   entry.delete(0,tk.END)
   text.delete("1.0", tk.END)

   url = "https://newsapi.org/v2/top-headlines"
   params={
          
    "country": "us",           # India ke news
    "category": news,  # Optional: category
    "page":1,
    'pageSize':5,
    "apiKey": "af2f2093181441abaa7b194e941a02a6"
   }
   response = requests.get(url, params=params)
   data=response.json()

   articles=data.get('articles')
   if not articles:
      text.insert('end','artical not found')
   else:
     for i, news in enumerate(articles, start=1):
        title=news.get('title', 'No Title')
        description=news.get('description', 'No Description')
        content=news.get('content', 'No Content')

        text.insert("end",f"\n\n#Title {i}:# {title}")
        text.insert("end",f"\nDescription: {description}")
        text.insert("end",f"\nContent: {content}")
        print("\n")

btn = tk.Button(root, text="Submit", command=show_name,activebackground="darkgray")
btn.pack()

text=tk.Text(root,height=200,width=150)
text.pack(pady=40)
text.tag_configure("bold", font=("Arial", 12, "bold"))
   
root.geometry("800x600")
root.mainloop()
