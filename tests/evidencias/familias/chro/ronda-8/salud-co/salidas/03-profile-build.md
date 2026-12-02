# /criterio-roles:profile-build 

# Borrador de perfil: 32211 Auxiliar de enfermería · Clínica Altos del Valle Sintética (900888321)

Dejé el borrador para la ocupación 32211. No apruebo el perfil: lo decide una persona. Los términos están vigentes (versión 1.4.0, aceptados por José Francisco Ñáñez el 2026-11-16).

**La ocupación.** El argumento no traía ni un código ni el nombre de un cargo. **Respuesta sugerida:** 32211 · Auxiliares de enfermería sintéticos. Es la ocupación del perfil PS-03, que según el reporte `profile-check` pide «Profesional» (CINE 6) cuando la ocupación exige CINE 2 a 4. El camillero (PS-05) y el coordinador de citas (PS-06) no tienen ocupación en la descarga del estándar, así que no se pueden armar desde ella.

**Lo que dice el estándar** (`talento.py ocupacion --id 32211`, CUOC F-03):
- **Función:** «Asistir el cuidado básico de los pacientes».
- **Destreza:** D31 · Cuidado de pacientes.
- **Conocimiento:** C45 · Medicina y salud.
- **Nivel de competencia:** 2, que suele exigir CINE 2 a 4.
- **CIUO-08:** 3221. **Ocupación afín:** 22211.

**El borrador**
- **T1:** Asistir el cuidado básico de los pacientes (CUOC 32211, función 1).
- **R1:** Cuidado de pacientes, destreza D31, apoyada en T1.
- **R2:** Medicina y salud, conocimiento C45, apoyado en T1.
- **R3:** Estudios de Bachiller (CINE 3), apoyado en T1.
- No tiene requisitos propios de la organización.
- Ningún requisito pide la edad, el sexo, el estado civil, la fotografía ni un dato sensible.

**Lo que decide la persona.** Estas son las respuestas sugeridas:
1. **Nivel de estudios:** Bachiller (CINE 3 en `education.levels`). Un nivel técnico no está en la equivalencia; para usarlo habría que agregarlo.
2. **Experiencia en lugar del título:** sí, porque la CUOC 2026 (numeral 3.2) admite la experiencia.
3. **Requisitos indispensables:** R1, R2 y R3.
4. **Lo que se excluye del estándar:** nada.

**Dónde quedó:** `estado-talento/900888321-clinica-altos-del-valle-sintetica/perfiles/borradores/32211-2026-11-16.md`, con «BORRADOR» en la primera línea. No escribí nada en `10-perfiles/`: si una persona aprueba el perfil, ella lo deja allí. El motor no da la fecha de la próxima revisión; la fija quien lo apruebe.

La corrida quedó registrada como `2026-11-16-profile-build-1`, con la salida en `corridas/salida-profile-build.md`.