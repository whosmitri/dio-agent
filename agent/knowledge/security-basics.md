# Fundamentos de Segurança Cibernética

## 1. Fundamentos de Segurança da Informação

### Tríade CIA
- **Confidencialidade:** acesso às informações somente por entidades autorizadas.
- **Integridade:** proteção contra alterações não autorizadas.
- **Disponibilidade:** garantia de acesso aos sistemas e dados quando necessário.

### Princípios de segurança
- Autenticidade e não repúdio.
- Rastreabilidade e auditoria.
- Privilégio mínimo.
- Defesa em profundidade.
- Segurança por padrão.
- Segregação de funções.

## 2. Redes e Segurança de Redes

### Modelos de rede
- **OSI:** Física, Enlace, Rede, Transporte, Sessão, Apresentação e Aplicação.
- **TCP/IP:** Acesso à Rede, Internet, Transporte e Aplicação.

### Protocolos importantes
| Protocolo | Finalidade |
|---|---|
| IP | Endereçamento e roteamento |
| TCP/UDP | Transporte de dados |
| DNS | Resolução de nomes |
| DHCP | Distribuição de IPs |
| HTTP/HTTPS | Comunicação web |
| SSH | Administração remota |
| SMTP/IMAP | Comunicação por e-mail |
| TLS | Criptografia de comunicações |
| FTP/SFTP | Transferência de arquivos |

### Conceitos de rede
- IPv4 e IPv6.
- Máscaras de sub-rede e CIDR.
- Gateway e roteamento.
- VLAN e segmentação.
- ACL e microsegmentação.
- DMZ.

### Controles de segurança
- **Firewall:** controla o tráfego de rede.
- **IDS/IPS:** detecta e previne intrusões.
- **WAF:** protege aplicações web.
- **VPN:** estabelece conexões criptografadas.
- **NAC:** controla o acesso de dispositivos à rede.

## 3. Sistemas Operacionais e Hardening

### Linux
- Usuários, grupos e permissões.
- Processos e serviços.
- Gerenciamento de pacotes.
- Logs e auditoria.
- SSH e firewall.
- Atualizações de segurança.

Permissões:
- `r`: leitura (4).
- `w`: escrita (2).
- `x`: execução (1).

Exemplo: `chmod 755 arquivo`.

### Windows
- Active Directory.
- Group Policy (GPO).
- Windows Defender.
- Windows Firewall.
- User Account Control (UAC).
- PowerShell e Event Viewer.
- BitLocker.

### Hardening
Hardening consiste em reduzir a superfície de ataque de sistemas.

Boas práticas:
- Remover serviços desnecessários.
- Aplicar atualizações.
- Restringir privilégios administrativos.
- Configurar firewalls.
- Utilizar MFA.
- Aplicar permissões adequadas.
- Monitorar logs.
- Proteger dados com criptografia.

## 4. Criptografia

### Criptografia simétrica
Utiliza a mesma chave para criptografar e descriptografar dados.
- AES.
- ChaCha20.

### Criptografia assimétrica
Utiliza um par de chaves pública e privada.
- RSA.
- ECC.

Aplicações: assinaturas digitais, certificados e comunicação segura.

### Hashes
Transformam dados em valores de tamanho definido.
- SHA-256.
- SHA-512.
- SHA-3.

Utilizados para verificar integridade. Não são criptografia reversível.

### Armazenamento de senhas
Algoritmos recomendados:
- Argon2id.
- scrypt.
- bcrypt.
- PBKDF2.

Boas práticas: salt individual, parâmetros de custo adequados e nunca armazenar senhas em texto puro.

### PKI e TLS
- **PKI:** infraestrutura de gerenciamento de certificados digitais.
- **CA:** Autoridade Certificadora.
- **TLS:** protege comunicações por criptografia e integridade.
- **HTTPS:** HTTP protegido por TLS.

## 5. Identidade e Controle de Acesso

- **Autenticação:** verifica a identidade.
- **Autorização:** determina as permissões de acesso.
- **MFA:** utiliza múltiplos fatores de autenticação.

Fatores:
- Conhecimento: senha ou PIN.
- Posse: token ou dispositivo.
- Inerência: biometria.

### Protocolos e padrões
- OAuth 2.0.
- OpenID Connect.
- SAML.
- LDAP.
- FIDO2 e Passkeys.

### Modelos de acesso
- **RBAC:** permissões por função.
- **ABAC:** permissões por atributos.
- **DAC:** permissões definidas pelo proprietário.
- **MAC:** permissões determinadas por políticas centralizadas.

## 6. Ameaças e Vulnerabilidades

### Malware
- Vírus.
- Worm.
- Trojan.
- Ransomware.
- Spyware.
- Rootkit.
- Keylogger.
- Botnet.
- Backdoor.

### Engenharia social
- Phishing.
- Spear phishing.
- Whaling.
- Smishing.
- Vishing.
- Pretexting.
- Baiting.
- Tailgating.

Prevenção: verificar remetentes, confirmar solicitações por canais independentes, utilizar MFA e proteger credenciais.

### Ameaças de rede
- DoS e DDoS.
- Spoofing.
- Sniffing não autorizado.
- Man-in-the-Middle (MitM).
- Sequestro de sessão.
- Envenenamento de DNS.
- Força bruta.
- Movimentação lateral.

### Vulnerabilidades de aplicações
- SQL Injection.
- Cross-Site Scripting (XSS).
- Cross-Site Request Forgery (CSRF).
- Server-Side Request Forgery (SSRF).
- Path Traversal.
- IDOR.
- Remote Code Execution (RCE).
- Falhas de autenticação e autorização.

O estudo deve priorizar identificação, causas, impactos, prevenção e correção.

## 7. Segurança de Aplicações e DevSecOps

### OWASP Top 10
Referência para os principais riscos de aplicações web.

Categorias da edição 2025:
1. Broken Access Control.
2. Security Misconfiguration.
3. Software Supply Chain Failures.
4. Cryptographic Failures.
5. Injection.
6. Insecure Design.
7. Authentication Failures.
8. Software or Data Integrity Failures.
9. Security Logging and Alerting Failures.
10. Mishandling of Exceptional Conditions.

### Desenvolvimento seguro
- Validação de entradas.
- Codificação de saídas.
- Consultas parametrizadas.
- Autenticação e autorização seguras.
- Proteção de sessões e APIs.
- Gestão de dependências e segredos.
- Criptografia adequada.
- Testes e revisão de código.

### DevSecOps
Integra segurança ao desenvolvimento e às operações.

- SAST: análise estática.
- DAST: análise dinâmica.
- SCA: análise de dependências.
- IAST: análise interativa.
- Segurança de pipelines CI/CD.

## 8. Segurança em Nuvem

### Modelos de serviço
- IaaS: infraestrutura como serviço.
- PaaS: plataforma como serviço.
- SaaS: software como serviço.

A segurança segue o modelo de responsabilidade compartilhada entre provedor e cliente.

### Controles essenciais
- IAM e MFA.
- Criptografia.
- Segmentação de redes.
- Gerenciamento de segredos.
- Monitoramento e auditoria.
- Gestão de vulnerabilidades.
- Proteção de armazenamento.

### Containers e Kubernetes
- Imagens e registries.
- Namespaces.
- RBAC.
- Network Policies.
- Secrets.
- Pod Security Standards.
- Isolamento e monitoramento de workloads.

## 9. Segurança Defensiva — Blue Team

### SIEM
Centraliza e correlaciona eventos de segurança.

Funcionalidades:
- Coleta de logs.
- Correlação de eventos.
- Alertas.
- Dashboards.
- Investigação de incidentes.

Exemplos: Splunk, Microsoft Sentinel, IBM QRadar e Elastic Security.

### EDR e XDR
- **EDR:** monitora e protege endpoints.
- **XDR:** integra informações de endpoints, redes, identidades e nuvem.

### Threat Hunting
Busca proativa por atividades suspeitas:
1. Formular hipóteses.
2. Coletar dados.
3. Investigar eventos.
4. Validar evidências.
5. Documentar resultados.

### Indicadores de comprometimento (IOC)
- Hashes suspeitos.
- IPs e domínios maliciosos.
- URLs suspeitas.
- Artefatos de execução.
- Alterações inesperadas.
- Eventos anormais de autenticação.

## 10. Segurança Ofensiva — Red Team

### Testes de invasão
Pentest é uma avaliação autorizada de segurança.

Modalidades:
- Black Box.
- Gray Box.
- White Box.

Etapas:
1. Definição de escopo e autorização.
2. Reconhecimento.
3. Identificação de ativos.
4. Avaliação de vulnerabilidades.
5. Validação controlada.
6. Análise de impacto.
7. Relatório e recomendações.
8. Reteste.

### Ferramentas
| Ferramenta | Finalidade |
|---|---|
| Nmap | Inventário de serviços |
| Wireshark | Análise de tráfego |
| Burp Suite | Segurança web |
| OWASP ZAP | Análise web |
| Metasploit | Validação de vulnerabilidades |
| Nessus | Avaliação de vulnerabilidades |
| OpenVAS | Gestão de vulnerabilidades |
| Trivy | Análise de imagens e dependências |
| Ghidra | Engenharia reversa |
| Autopsy | Forense digital |

Utilizar ferramentas exclusivamente em ambientes próprios ou com autorização explícita.

## 11. Inteligência de Ameaças

### MITRE ATT&CK
Framework que documenta táticas e técnicas utilizadas por adversários.

Principais táticas:
- Reconnaissance.
- Initial Access.
- Execution.
- Persistence.
- Privilege Escalation.
- Defense Evasion.
- Credential Access.
- Discovery.
- Lateral Movement.
- Collection.
- Command and Control.
- Exfiltration.
- Impact.

### Threat Intelligence
Coleta e análise de informações sobre ameaças.

Categorias:
- Estratégica.
- Tática.
- Operacional.
- Técnica.

### MITRE D3FEND
Base de conhecimento de técnicas e contramedidas defensivas.

## 12. Resposta a Incidentes e Forense Digital

### Ciclo de resposta
1. Preparação.
2. Identificação e análise.
3. Contenção.
4. Erradicação.
5. Recuperação.
6. Lições aprendidas.

### Preservação de evidências
- Preservar integridade.
- Documentar procedimentos.
- Registrar datas e horários.
- Manter cadeia de custódia.
- Evitar alterações desnecessárias.
- Utilizar cópias forenses quando aplicável.

### Forense digital
- Análise de discos.
- Análise de memória.
- Forense de redes.
- Forense de sistemas.
- Forense de dispositivos móveis.
- Análise de logs e artefatos.

## 13. Segurança de Dados e LGPD

### Proteção da informação
Classificação:
- Pública.
- Interna.
- Confidencial.
- Restrita.

Práticas:
- Criptografia em repouso e em trânsito.
- Controle de acesso.
- Minimização de dados.
- Anonimização e pseudonimização.
- Backup.
- Retenção adequada.
- Descarte seguro.

### LGPD
A Lei nº 13.709/2018 estabelece regras para o tratamento de dados pessoais no Brasil.

Conceitos:
- Dado pessoal e dado sensível.
- Titular.
- Controlador.
- Operador.
- Encarregado.
- Tratamento.
- Bases legais.
- Direitos dos titulares.
- Incidentes de segurança.

Princípios: finalidade, adequação, necessidade, transparência, segurança, prevenção e responsabilização.

## 14. Governança e Gestão de Riscos

### Gestão de riscos
Identificar, analisar, avaliar e tratar riscos.

Conceitos:
- Ativos.
- Ameaças.
- Vulnerabilidades.
- Probabilidade.
- Impacto.
- Risco inerente.
- Risco residual.

Tratamento:
- Mitigar.
- Transferir.
- Aceitar.
- Evitar.

### Frameworks e padrões
- **NIST CSF:** Govern, Identify, Protect, Detect, Respond e Recover.
- **ISO/IEC 27001:** sistema de gestão de segurança da informação.
- **ISO/IEC 27002:** controles de segurança.
- **CIS Controls:** controles priorizados.
- **NIST SP 800-53:** controles de segurança e privacidade.
- **NIST SP 800-61:** resposta a incidentes.

## 15. Continuidade e Recuperação de Desastres

### Backups
Tipos:
- Completo.
- Incremental.
- Diferencial.

Boas práticas:
- Manter cópias isoladas.
- Criptografar backups.
- Testar restaurações.
- Definir retenção.
- Restringir acessos.

### Estratégia 3-2-1
- Três cópias dos dados.
- Dois tipos de armazenamento.
- Uma cópia externa ou isolada.

### RPO e RTO
- **RPO:** perda máxima de dados aceitável, medida em tempo.
- **RTO:** tempo desejado para restabelecer um serviço.

## 16. Laboratórios de Segurança

### Plataformas educacionais
- OWASP Juice Shop.
- DVWA.
- WebGoat.
- TryHackMe.
- Hack The Box Academy.
- PortSwigger Web Security Academy.
- CyberDefenders.

### Tecnologias
- VirtualBox.
- VMware.
- Docker.
- Linux.
- Windows Server.
- Kali Linux.
- Security Onion.

---

## 17. Referências Técnicas Oficiais

| Organização | Referência | Endereço |
|---|---|---|
| NIST | Segurança cibernética | https://www.nist.gov/cybersecurity |
| OWASP | Segurança de aplicações | https://owasp.org/ |
| MITRE | ATT&CK | https://attack.mitre.org/ |
| MITRE | D3FEND | https://d3fend.mitre.org/ |
| CIS | Controles de segurança | https://www.cisecurity.org/ |
| CISA | Segurança cibernética | https://www.cisa.gov/ |
| CERT.br | Segurança na Internet | https://www.cert.br/ |
| ANPD | Proteção de dados | https://www.gov.br/anpd/ |
| PortSwigger | Segurança web | https://portswigger.net/web-security |
| Microsoft | Segurança | https://learn.microsoft.com/security/ |
| Red Hat | Segurança Linux | https://access.redhat.com/security/ |

**Nota:** consultar sempre as documentações oficiais para verificar atualizações, versões e recomendações técnicas.