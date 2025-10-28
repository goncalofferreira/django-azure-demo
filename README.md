## ✅ Goal

In this project, I worked with a Django application fully integrated into the Azure ecosystem.
The goal was to create a complete architecture — from development to monitoring and security — simulating a real production scenario 
with three environments: dev, tst, and prod.

The app have just one endpoint:

- **PRD:** https://django-demo-webapp-dydghdfxbua6f8hy.westeurope-01.azurewebsites.net/home/
- **DEV:** https://django-demo-webapp-dev-h6cte9bgd3beemgb.westeurope-01.azurewebsites.net/home/
- **TST:** https://django-demo-webapp-tst-f3cpcmfmfzb3affu.westeurope-01.azurewebsites.net/home/

I started by containerizing the application with Docker, which allowed me to have a consistent image across all environments.


## ⚙️ Azure DevOps

Then, in Azure DevOps, since my subscription didn’t support Microsoft-hosted agents, I configured a self-hosted agent pool to run the pipelines.
After that, I created environments (dev, tst) and linked them to the pipelines.

![alt text](azure_django_demo/images/image-2.png)
![alt text](azure_django_demo/images/image-3.png)

I configured automated pipelines to build the Docker image, publish it to the Azure Container Registry, and then deploy automatically to the App Service for each environment.
![alt text](azure_django_demo/images/image-5.png)
![alt text](azure_django_demo/images/image-7.png)

## 🔒 Azure Key Vault & Web App

For security, I used Azure Key Vault to store all the application secrets, such as the Django secret key, allowed hosts, and other sensitive data.
The Web Apps access the Key Vault through Managed Identity, eliminating the need to store credentials in the code or in the pipelines.

![alt text](azure_django_demo/images/image-4.png)
![alt text](azure_django_demo/images/image-6.png)
![alt text](azure_django_demo/images/image-12.png)

## 💡 Azure Application Insights

Next, I integrated Application Insights to monitor the application. I configured it inside the WSGI file, which allows me to collect real-time metrics.
Using Log Analytics and KQL queries, I can check HTTP requests, exceptions, and other logs.

![alt text](azure_django_demo/images/image-8.png)
![alt text](azure_django_demo/images/image-9.png)


## 🩺 Azure Monitor

Finally, I used Azure Monitor to create an Alert Rule that triggers whenever there are more than two failed requests within five minutes, and I set up an Action Group to send email notifications.

![alt text](azure_django_demo/images/image-10.png)
![alt text](azure_django_demo/images/image-11.png)
![alt text](azure_django_demo/images/image-13.png)