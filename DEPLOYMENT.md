# Django Deployment Guide

## Project Overview
This is a Django project for Right Tec Medical Solutions website with the following features:
- Medical equipment and supplies catalog
- Partner management system
- Project portfolio
- Admin dashboard

## Pre-deployment Checklist
- [x] Static files collected (`python manage.py collectstatic`)
- [x] Production settings configured
- [x] Requirements file created
- [ ] Environment variables set
- [ ] Database configured for production
- [ ] Domain configured

## Deployment Options

### Option 1: Shared Hosting (cPanel)
1. Upload project files to `/home/username/public_html/`
2. Create Python application in cPanel
3. Set up passenger_wsgi.py
4. Configure .htaccess for Django

### Option 2: VPS/Dedicated Server
1. Install required dependencies:
   ```bash
   sudo apt update
   sudo apt install python3 python3-pip python3-venv nginx postgresql
   ```

2. Set up virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements_prod.txt
   ```

3. Configure database (PostgreSQL recommended):
   ```bash
   sudo -u postgres createdb righttec_db
   sudo -u postgres createuser righttec_user
   ```

4. Configure Gunicorn:
   ```bash
   gunicorn --workers 3 --bind unix:/run/gunicorn.sock config.wsgi:application
   ```

5. Configure Nginx:
   ```nginx
   server {
       listen 80;
       server_name yourdomain.com www.yourdomain.com;
       
       location /static/ {
           alias /path/to/your/project/staticfiles/;
       }
       
       location /media/ {
           alias /path/to/your/project/media/;
       }
       
       location / {
           proxy_pass http://unix:/run/gunicorn.sock;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

### Option 3: PaaS (Heroku, DigitalOcean App Platform)
1. Create `Procfile`:
   ```
   web: gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
   ```

2. Deploy using platform CLI

## Environment Variables
Create `.env` file with:
```
SECRET_KEY=your-secure-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://username:password@host:port/dbname
```

## Database Migration
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## Security Considerations
- Use HTTPS in production
- Keep Django and dependencies updated
- Regular database backups
- Monitor error logs
- Use firewall to restrict access

## Post-deployment Testing
1. Check all pages load correctly
2. Test admin panel functionality
3. Verify static files are served
4. Test forms and user interactions
5. Check mobile responsiveness

## Maintenance
- Regular updates: `pip install --upgrade -r requirements_prod.txt`
- Database backups: `python manage.py dumpdata > backup.json`
- Log monitoring: Check `/var/log/nginx/error.log` and Django logs

## Troubleshooting
- 500 errors: Check Django logs and permissions
- Static files not loading: Verify `STATIC_ROOT` and web server config
- Database errors: Check connection string and permissions
- Permission denied: Fix file permissions with `chmod` and `chown`
