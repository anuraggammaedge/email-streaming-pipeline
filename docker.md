docker build \
-t email-consumer \
-f docker/consumer/Dockerfile .

docker run email-consumer

docker build \
-t spark-streaming \
-f docker/spark/Dockerfile .


docker compose build producer
docker compose run --rm producer

-------------- General Commands ------------------

docker compose start
docker compose restart <container_name>
docker compose up
docker compose up build
docker compose up build --no-cache
docker compose up build --no-cache <container_name>
docker compose up build --no-cache streaming-email-pipeline-spark-job
docker compose up -d // background
docker compose up -d --force-recreate //recreate container

docker compose stop
docker stop <container_id>

docker compose down   -- remove containers and networks
docker compose down -v -- remove containers, networks, volumes.
docker compose down -rmi all --remove containers and networks, images

docker ps      -- list all the running containers
docker ps -a   -- list all the containers
docker ps -q  -- only containers Ids.

docker container prune -- remove stopped containers

docker logs <container_id>  -- why container exited.
docker logs -f <container_id>  -- why container exited - Live logs
docker compose logs -f <container_name>  // Live specific container logs


### Enter Contanier 
docker exec -it <contanier_id> bash  // open shell in running contanier





# Kafka partition

1. docker exec -it <> bash

2.  kafka-topics --bootstrap-server localhost:9092 --list

3.  kafka-topics --bootstrap-server localhost:9092 --describe --topic user-events

4. kafka-topics --bootstrap-server kafka:9092  --alter --topic user-events --partitions 12

5. 
