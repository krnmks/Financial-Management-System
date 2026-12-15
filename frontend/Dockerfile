# உற்பத்திக்கு உகந்த இலகுரக Nginx படத்தைப் பயன்படுத்துதல்
FROM nginx:stable-alpine

# நமது கஸ்டம் index.html கோப்பை Nginx வெப் சர்வர் ஃபோல்டருக்குள் நகலெடுத்தல்
COPY index.html /usr/share/nginx/html/index.html

# Nginx இயல்புநிலையாக போர்ட் 80-ஐப் பயன்படுத்தும்
EXPOSE 80

# Nginx சர்வரை பின்னணியில் ஓடவிடாமல் நேரடியாக இயக்குதல்
CMD ["nginx", "-g", "daemon off;"]

