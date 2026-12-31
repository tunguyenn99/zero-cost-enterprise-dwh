# 14. Platform, CI and admin tools

[Tiếng Việt](#14-nền-tảng-ci-và-công-cụ-quản-trị)

**Status:** Accepted, Kafka UI replacement needed · **Tools:** Docker Compose, uv, GitHub Actions, Adminer, Kafka UI

## Context

The 25 services in `compose.yaml` must start the same way on another computer, in groups that fit in 8 GB. Every push must be checked.

## Comparison

| Running services | Strengths | Weaknesses for this lab |
|---|---|---|
| **Docker Compose** (chosen) | One file. Profiles start only the group you need. Secrets are mounted as files | One machine, no automatic failover |
| Kubernetes (kind, k3s) | Close to production | Takes memory the data services need, and adds many concepts |
| Podman Compose | No central daemon, can run without root | Compose features such as profiles and health conditions need testing |

| Python packages | Strengths | Weaknesses for this lab |
|---|---|---|
| **uv** (chosen) | Fast. Locks packages and installs the right Python version | Younger than pip and Poetry |
| Poetry | Mature, good for publishing libraries | Slower, does not cover Python versions as fully |
| pip with pip-tools | Closest to standard Python | More manual steps |

| CI | Strengths | Weaknesses for this lab |
|---|---|---|
| **GitHub Actions** (chosen) | Next to the code, free on standard runners for public repositories | Tied to GitHub |
| GitLab CI | Strong pipelines and self-hosting | The repository would have to move or be mirrored |
| Jenkins | Very flexible | A server to run and patch |

| Admin screens | Strengths | Weaknesses for this lab |
|---|---|---|
| **Adminer** (chosen) | One small container for PostgreSQL and MySQL | Basic interface |
| CloudBeaver | Richer editor, more databases | Heavier |
| **Kafka UI by Provectus** (chosen) | Shows topics, messages and connectors | No code changes since July 2024 |
| Kafbat UI | Active fork by the original core contributors | Needs a configuration check before switching |
| Redpanda Console | Good message viewer | Different configuration |

## Why these

- Compose profiles are what make this many tools possible on 8 GB.
- `uv.lock` makes the lab and CI use the same packages.
- The repository already lives on GitHub, so checks need no extra service. A self-hosted runner is avoided because the repository is public.

## Costs

- Metadata deployment runs from GitHub, so OpenMetadata needs a public HTTPS address ([setup](../../../openmetadata/README.md)).
- Kafka UI gets no security fixes. It is read-only here and bound to 127.0.0.1.

## Revisit when

Now for Kafka UI: test `ghcr.io/kafbat/kafka-ui`. Consider Kubernetes only if the lab moves to several machines.

Sources: [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/), [uv](https://docs.astral.sh/uv/), [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [Provectus Kafka UI](https://github.com/provectus/kafka-ui), [Kafbat UI](https://github.com/kafbat/kafka-ui)

# 14. Nền tảng, CI và công cụ quản trị

**Trạng thái:** Đã chọn, cần thay Kafka UI · **Công cụ:** Docker Compose, uv, GitHub Actions, Adminer, Kafka UI

## Bối cảnh

25 dịch vụ trong `compose.yaml` phải khởi động giống nhau trên máy khác, theo từng nhóm vừa với 8 GB. Mỗi lần push đều phải được kiểm tra.

## So sánh

| Chạy dịch vụ | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Docker Compose** (chọn) | Một file. Profile chỉ bật nhóm cần dùng. Khóa được mount dạng file | Chỉ một máy, không tự chuyển sang máy khác khi lỗi |
| Kubernetes (kind, k3s) | Gần với production | Chiếm bộ nhớ mà dịch vụ dữ liệu cần, thêm nhiều khái niệm |
| Podman Compose | Không có daemon trung tâm, chạy được không cần root | Phải kiểm thử lại các tính năng như profile và điều kiện health |

| Thư viện Python | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **uv** (chọn) | Nhanh, khóa thư viện và cài đúng phiên bản Python | Mới hơn pip và Poetry |
| Poetry | Đã chín, tốt cho việc phát hành thư viện | Chậm hơn, quản lý phiên bản Python không đầy đủ bằng |
| pip với pip-tools | Gần chuẩn Python nhất | Nhiều bước thủ công hơn |

| CI | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **GitHub Actions** (chọn) | Nằm cạnh mã nguồn, miễn phí với runner chuẩn cho repo công khai | Gắn với GitHub |
| GitLab CI | Pipeline mạnh, tự vận hành được | Phải chuyển hoặc đồng bộ repo sang |
| Jenkins | Rất linh hoạt | Thêm một máy chủ phải chạy và vá lỗi |

| Giao diện quản trị | Điểm mạnh | Điểm yếu với lab này |
|---|---|---|
| **Adminer** (chọn) | Một container nhỏ cho cả PostgreSQL và MySQL | Giao diện cơ bản |
| CloudBeaver | Trình soạn thảo tốt hơn, nhiều database hơn | Nặng hơn |
| **Kafka UI của Provectus** (chọn) | Xem được topic, message và connector | Mã nguồn không thay đổi từ tháng 7/2024 |
| Kafbat UI | Bản fork còn hoạt động, do nhóm phát triển chính ban đầu làm | Phải kiểm tra cấu hình trước khi chuyển |
| Redpanda Console | Xem message tốt | Cấu hình khác |

## Lí do chọn

- Nhờ profile của Compose mà nhiều công cụ như vậy chạy được trên máy 8 GB.
- `uv.lock` giúp lab và CI dùng cùng bộ thư viện.
- Repo đã ở trên GitHub nên không cần thêm dịch vụ để kiểm tra. Không dùng self-hosted runner vì repo công khai.

## Đánh đổi

- Bước deploy metadata chạy từ GitHub, nên OpenMetadata cần địa chỉ HTTPS công khai ([cách cài](../../../openmetadata/README.md)).
- Kafka UI không còn bản vá bảo mật. Trong lab, nó chỉ được đọc và chỉ mở trên 127.0.0.1.

## Khi nào xem lại

Ngay bây giờ với Kafka UI: thử `ghcr.io/kafbat/kafka-ui`. Chỉ cân nhắc Kubernetes khi lab chạy trên nhiều máy.

Nguồn: [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/), [uv](https://docs.astral.sh/uv/), [chi phí GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [Kafka UI của Provectus](https://github.com/provectus/kafka-ui), [Kafbat UI](https://github.com/kafbat/kafka-ui)
