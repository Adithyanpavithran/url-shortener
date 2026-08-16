from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_project_files_exist():
    assert (PROJECT_ROOT / "backend").exists()
    assert (PROJECT_ROOT / "docker-compose.yml").exists()
    assert (PROJECT_ROOT / "nginx").exists()
    assert (PROJECT_ROOT / "README.md").exists()


def test_dockerfile_exists():
    assert (PROJECT_ROOT / "backend" / "Dockerfile").exists()


def test_nginx_config_exists():
    assert (PROJECT_ROOT / "nginx" / "nginx.conf").exists()
