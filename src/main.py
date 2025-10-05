#----------- Import libraries --------------#
from fastapi import FastAPI
from routes import base, data

#----------- Import files --------------#



app = FastAPI()  # Creat main app instance
app.include_router(base.base_router) # Include base router
app.include_router(data.data_router)