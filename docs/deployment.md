# Deploying Gadded on Huawei Cloud

For the first release on an existing Windows host, follow the [IIS preview guide](windows-preview.md). That route uses a local PostgreSQL container and a private file volume.

[Project context](../context/README.md) · [Service verification](../context/services/huawei-cloud.md) · [Configuration](../context/services/environment.md)

You create the paid resources in the Huawei Cloud console. The application needs one ECS
server, one RDS for PostgreSQL instance, one OBS bucket, and one IAM user, all in the same region.
Confirm the region offers all of them before you start.

## 1. Create the resources

1. **VPC and security groups.** For ECS, allow inbound 80 and 443 from anywhere and 22 from your
   own IP only. For RDS, allow 5432 only from the ECS security group. Do not give RDS a public IP.
2. **RDS for PostgreSQL.** Create a database named `gadded` and a database user that owns it.
3. **OBS.** Create a **private** bucket.
4. **IAM.** Create a user with programmatic access only, and a policy that allows only
   `obs:object:PutObject` and `obs:object:GetObject` on that bucket's objects. Save its access keys.
5. **ECS.** Create a Linux server with an elastic IP. Install Docker with the Compose plugin.
6. **MaaS (optional).** Enable a model and create an API key for the Arabic/English explanation.
   The OpenAI-compatible endpoint is documented for CN-Hong Kong.

## 2. Configure the server

1. Point a domain name at the elastic IP and get a TLS certificate for it. Put `fullchain.pem`
   and `privkey.pem` in one folder.
2. Copy the repository to the server, then `cp .env.example .env` and `chmod 600 .env`.
3. Fill in the production values. URL-encode special characters in the database password.

## 3. Start and check

```bash
docker compose -f compose.prod.yaml up -d --build --wait
curl https://YOUR_DOMAIN/api/health
```

Tables are created on first start. Then follow the demonstration steps in the entry form:
create an account, upload a CSV, run an assessment, request the explanation, and download the
report. Check the `assessments` and `stored_files` tables in RDS and the matching objects in OBS.
Sign out, sign in again, reopen the project, and download the same report.

## Notes

- Anyone who can open the site can create an account. Close port 443 to the public when the
  demonstration is over.
- `create_tables` adds missing tables but does not change existing ones.
- MaaS receives selected assessment facts and citations. When company search is enabled,
  the server sends search criteria to Groq and passes evidence to Gemini for extraction.
