# 4business.ai

Redirects to **https://2study.ai/4biz/**

## DNS

`@` and `www` → **A record** → same IP as 2study.ai.

## Server

```bash
sudo cp deploy/nginx-4business.ai.conf /etc/nginx/sites-available/4business.ai
sudo ln -sf /etc/nginx/sites-available/4business.ai /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d 4business.ai -d www.4business.ai
```

After certbot, edit the new HTTPS block for 4business.ai and add:

`return 301 https://2study.ai/4biz/;`

Then `sudo nginx -t && sudo systemctl reload nginx`.
