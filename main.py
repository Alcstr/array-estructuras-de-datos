import webview
from app import app

if __name__ == '__main__':
    window = webview.create_window(
        title='Data Structures', 
        url=app, 
        width=1100, 
        height=800,
        min_size=(800, 600)
    )
    
    webview.start()
