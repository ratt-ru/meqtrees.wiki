## Init

 ```
gcloud auth login
gcloud config set project meerkat-7-gazing
gcloud config set compute/zone europe-west1-a 
```

## Create persistent disk for MS storage

https://developers.google.com/compute/docs/disks

 ```
gcloud compute disks create oms-3c147-data --size 200 
```

## Create VM instance

 ```
gcloud compute disks create oms-1 --source-snapshot oms-papino-3
gcloud compute disks create oms-1-data --size 200 
gcloud compute instances create oms-1 --machine-type n1-standard-1 --disk name=oms-1 mode=rw boot=yes auto-delete=yes --disk oms-3c147-data mode=ro --disk oms-1-data mode=rw 
```
