root /usr/share/nginx/html;
index index.html;
client_max_body_size 1m;
add_header X-Content-Type-Options nosniff always;
add_header Referrer-Policy strict-origin-when-cross-origin always;
proxy_set_header Host $host;
proxy_set_header X-Real-IP $remote_addr;
location ~ ^/api/auth/(login|register)$ {
    limit_req zone=login burst=10 nodelay;
    limit_req_status 429;
    proxy_pass http://api_server;
}
location /api/ {
    proxy_pass http://api_server;
    proxy_read_timeout 600s;
    proxy_connect_timeout 3s;
}
location /assets/ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
location / { try_files $uri $uri/ /index.html; }
