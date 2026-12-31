#!/bin/sh
set -eu
for n in $(seq 1 60); do
    if mc alias set lab http://minio:9000 storageadmin "$(cat /run/secrets/minio_root)" >/dev/null 2>&1; then break; fi
    sleep 2
done
mc mb --ignore-existing lab/archive
cat >/tmp/archive.json <<'JSON'
{"Version":"2012-10-17","Statement":[
  {"Effect":"Allow","Action":["s3:GetBucketLocation","s3:ListBucket","s3:ListBucketMultipartUploads"],"Resource":["arn:aws:s3:::archive"]},
  {"Effect":"Allow","Action":["s3:GetObject","s3:PutObject","s3:DeleteObject","s3:AbortMultipartUpload","s3:ListMultipartUploadParts"],"Resource":["arn:aws:s3:::archive/warehouse/*"]}
]}
JSON
mc admin policy create lab archive-writer /tmp/archive.json
mc admin user add lab spark-writer "$(cat /run/secrets/minio_writer)"
mc admin policy attach lab archive-writer --user spark-writer
