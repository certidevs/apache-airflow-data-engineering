for pieza in scheduler triggerer; do
  contenedor=$(docker compose ps -q "$pieza")
  echo "$pieza: $(docker stats --no-stream --format '{{.MemUsage}}' "$contenedor" | cut -d/ -f1)"
done
