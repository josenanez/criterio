# 0005 · Rostrum corporativo: el gestor de agentes de la organización

**Pedido (palabras de José, 28-dic-2026).**
- «Después vamos con el widget para el celular y el avance de sincronización y gestión de un CEO a sus equipos».
- «Debemos evolucionar Rostrum al siguiente nivel para una corporación: no podemos seguir operando como si fuera un proyecto que corre en la máquina de uno de los empleados. Este es el gestor de agentes que nos ayuda a avanzar en nuestro negocio».

**Problema que resuelve.**
- Hoy Rostrum y los agentes corren en el computador de una persona. Si esa persona se va, se apaga el equipo o cambia de cargo, la organización pierde la historia, las corridas y las peticiones.
- No hay identidad: la página dice «quien pregunta es quien dice ser». Una corporación necesita saber quién pidió qué, quién vio qué y quién decidió.
- Cada área ve su propio avance (0004), pero el CEO no tiene un solo lugar para ver a todos sus equipos ni para pedirles algo.
- Los agentes corren cuando alguien se acuerda. Un gestor los corre con calendario, con presupuesto y con registro.

**Resultado esperado.**
1. **Un servidor de la organización, no un portátil.** Rostrum corre como servicio en la infraestructura de la organización (su nube o su centro de datos), en una imagen de contenedor con versión, respaldo y actualización. Criterio no opera ningún servidor: los datos no salen de la organización (decisión 0025 intacta).
2. **Identidad y roles.** Entrada con el SSO de la organización (Entra ID, Google Workspace u Okta, por OIDC). Roles: dirección (ve todo), responsable de área (su familia), analista (corre y pregunta), auditor (solo lee, con el registro). Cada petición, corrida y lectura queda firmada con la persona.
3. **Los agentes corren en el servidor.** Corridas programadas y a pedido, sin una sesión abierta en el portátil de nadie, con la cuenta de la organización para el modelo de lenguaje (LLM). Tope de tokens por área y por mes, con aviso antes de llegar.
4. **Las fuentes son las de la organización.** Los documentos se toman de sus repositorios (SharePoint, Google Drive, una carpeta de red) con permisos de solo lectura, en vez de carpetas locales.
5. **El parte del CEO.** Una fila por área con el parte de 0004 (qué cambió, qué te necesita, qué sigue), y la petición a un área desde el celular. El celular entra con el mismo SSO, por HTTPS.
6. **El registro.** Quién pidió, quién corrió, qué salió, quién lo leyó y quién decidió. Solo se agrega; no se borra (como la historia de hoy).

**Lo que no cambia.** Ningún agente aprueba, califica ni decide. El modelo de lenguaje (LLM) extrae con su cita, el código calcula y la decisión sigue siendo de la persona. La versión de una persona en su computador sigue existiendo: es la puerta de entrada y la de las pruebas.

**Decisiones de José (28-dic-2026).**
- **Dónde corre: en los dos.** Una sola imagen de contenedor que sirve en la nube de la organización (Azure, AWS o Google Cloud) y en su centro de datos.
- **Con qué cuenta: la API de la organización.** Los agentes corren en el servidor con su clave (Claude Agent SDK o `claude -p`), con corridas programadas, tope por área y costo medido por corrida.
- **El primer SSO: Microsoft Entra ID**, por OIDC, para que Google Workspace y Okta se sumen después casi sin cambios.

**Restricciones.** Las decisiones 0001 a 0041. WCAG 2.2 AA y los dos idiomas. Sin servicios de terceros fuera de los de la organización y del proveedor del modelo de lenguaje (LLM) que ella misma contrata. La versión corporativa admite dependencias dentro de su imagen (validar tokens de Entra ID lo exige); la versión de una persona sigue sin ellas.

**Cómo sabremos que funcionó.**
- Rostrum se instala con un solo comando en un servidor limpio y abre con SSO.
- Una corrida programada se hace sola, sin ninguna sesión abierta, y queda en el registro con su costo.
- El CEO ve el parte de tres áreas en el celular y le deja una pregunta a una; el área la ve firmada.
- Un auditor reconstruye quién pidió y quién leyó un caso.

**Aprobada por José:** 28-dic-2026 («aprobado», con el plan de siete fases).
