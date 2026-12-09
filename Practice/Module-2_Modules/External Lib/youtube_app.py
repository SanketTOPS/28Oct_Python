from pytubefix import YouTube

url="https://www.youtube.com/embed/K2t8ZevRbY0?si=KEPeb5l0RfDdnoN_"

YouTube(url).streams.first().download()