# Practica 04 - Desplegar un recurso real y medir su coste en Azure

## 1. Estimación de los costes de la máquina virtual, el disco y la IP estática

Estimación realizada con la calculadora de precios de Azure para la máquina virtual, el disco administrado y la dirección IP pública estática.

![Calculadora de precios 1](./IMG/Calculadora_de_precio1.png)
![Calculadora de precios 2](./IMG/Calculadora_de_precio2.png)
![Calculadora de precios 3](./IMG/Calculadora_de_precio3.png)

---

## 2. Tabla de estimación de gastos

| Escenario | Horas | Cómputo | Disco (72h) | IP | Total (US$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **A. VM encendida todo el laboratorio** | 72 | $3,46 | $2,60 | $0,26 | **$6,32** |
| **B. VM con apagado automático nocturno (~12 h/día)** | 36 | $1,73 | $2,60 | $0,13 | **$4,46** |
| **C. VM encendida solo 8 h en total** | 8 | $0,38 | $2,60 | $0,03 | **$3,01** |

---

## 3. Creación del Resource Group en Azure

Creación del grupo de recursos `rg-practica04-vm-alumno01`.

![Creación Resource Group](./IMG/Creacion_ResourceGroup.png)

---

## 4. Creación de Tags

Asignación de las etiquetas globales (`Project`, `Department`, `Environment`, `Owner`, `CostCenter`).

![Creación de Tags](./IMG/Creacion_Tags.png)

---

## 5. Creación de Budget

Configuración del presupuesto asignado para la prueba, con cuatro alertas: Actual 50 %, 80 %, 100 % y Forecasted 100 %.

![Creación de Budget](./IMG/Creacion_Budget.png)

---

## 6. Selección del tamaño (Size) de la VM

Selección de la serie B2s_v2 debido a la falta de disponibilidad del tamaño B2 en la región inicial.

![Elección de Size](./IMG/Eleccion_de_size.png)

---

## 7. Preparación del disco

Configuración del disco de sistema operativo.

![Disco VM](./IMG/Disco_VM.png)

---

## 8. Preparación de la IP de la VM

Configuración de la dirección IP y la red virtual.

![IP VM](./IMG/Ip_VM.png)

---

## 9. Configuración del Auto-shutdown

Activación del apagado automático para reducir costes.

---

## 10. Configuración de los Tags de la Virtual Machine

Asignación de las etiquetas del proyecto a la máquina virtual.

![Tags VM](./IMG/tags_vm.png)

---

## 11. Revisar y crear (Cambio de ubicación a Spain Central)

Revisión final de la configuración y ajuste de la región a `Spain Central`.

![Revisar y Crear](./IMG/revisar%20y%20crear.png)

---

## 12. Despliegue de la VM

Ejecución y despliegue del recurso en la suscripción.

![Deployment VM](./IMG/deployment_vm.png)

---

## 13. Comprobación de los Tags

Verificación final de la columna y valores de las etiquetas asignadas en el listado de recursos.

![Comprobación de Tags](./IMG/comprobacion%20de%20tags.png)

---

## 14. Comprobación de gastos por recurso

**Etiquetas y coste generado por recurso:**

| Recurso | Tipo | ¿Tiene los 5 tags? | ¿Genera coste? |
| :--- | :--- | :---: | :---: |
| `vm-practica04-alumno01` | Virtual machine | Sí | Sí |
| `vm-practica04-alumno01_OsDisk_1_a89907cfce6c4d0da0910fccca723d3b` | Disk | Sí | Sí |
| `vm-practica04-alumno01-ip` | Public IP address | Sí | Sí |
| `vm-practica04-alumno01258` | Network interface | Sí | No |
| `vm-practica04-alumno01-nsg` | Network security group | Sí | No |
| `vnet-spaincentral-1` | Virtual network | Sí | No |

**Coste acumulado:**

| Recurso | Coste acumulado |
| :--- | :---: |
| Máquina virtual | €0,13 |
| Disco | €0,05 |
| IP pública | €0,06 |
| Otros | €0,00 |
| **Total (Actual Cost)** | **€0,23** |

---

## 15. Costes agrupados por meter

![Costes por meter](./IMG/CostesPorMeter.png)

---

## 16. Ver coste diario

![Coste diario](./IMG/Coste%20diario.png)

---

## 17. Gastos del tag de Project

![Coste por tag project](./IMG/Coste%20por%20tag%20project.png)

---

## 18. Predicción del gasto

No me sale la predicción del gasto (Forecast) aunque hayan pasado 24 h.

---

## 19. Alertas

No saltó ninguna alerta aún.

---

## 20. Comprobación de que la máquina virtual está apagada

La VM aparece en estado **Stopped (deallocated)**.

---

## 21. Comparar estimación y coste real

| Concepto | Estimado (Sección 3 - Escenario 8h) | Real (Cost Analysis) | Diferencia |
| :--- | :---: | :---: | :---: |
| Cómputo | €0,38 | €0,21 | -€0,17 |
| Disco | €0,16 | €0,12 | -€0,04 |
| IP pública | €0,18 | €0,15 | -€0,03 |
| **Total** | **€0,72** | **€0,48** | **-€0,24** |

---

## 22. Preguntas

**2. ¿Qué componente se desvió más de lo estimado? ¿Por qué?**

El cómputo. Aunque estuvo encendida unas 24 h, el coste acumulado real registrado en Azure para la VM fue de solo €0,21 (frente a los $1,73 o $3,46 estimados para mayor tiempo continuo).

**3. ¿Algún coste no estaba en tu estimación?**

Sí, los cargos secundarios por I/O Operations del disco (E4 LRS Disk Operations) y la transferencia de datos de salida (Bandwidth / Intra Continent Data Transfer Out). Aunque su valor en Cost Analysis es inferior a €0,01, son costes dinámicos generados por el tráfico de red y la lectura/escritura del sistema operativo.

**4. Si DataNova tuviera que mantener este servidor para 10 analistas durante un mes, 8 horas al día y 22 días, ¿qué coste estimarías con los datos reales que has obtenido?**

Calculando un esquema de uso laboral con apagado automático fuera de horario (176 horas mensuales de cómputo):

- Cómputo (176 h a ~€0,026/h): €4,58
- Disco SSD Estándar E4 (30 días fijos): €2,40
- IP pública estática (720 h / mes completo): €2,83
- **Coste mensual estimado por servidor: ~€9,81 / mes**

---

## 23. Eliminar el Resource Group

![Eliminar resource group](./IMG/eliminar%20resource%20group.png)

---

## 24. Informe final

| Elemento | Resultado |
| :--- | :--- |
| **Nombre de la práctica** | Práctica 04 — VM Linux con control de costes |
| **Resource Group** | `rg-practica04-vm-alumno01` |
| **Servicios utilizados** | Virtual Machines (Standard_B2s_v2), Managed Disks (SSD Estándar E4), Public IP, Virtual Network, Network Security Group, Network Interface, SSH Key |
| **Coste estimado antes de desplegar** | €0,72 (Estimación laboratorio 8h - Escenario C) / $3,01–$4,46 (según uso) |
| **Budget disponible** | Suscripción Azure for Students (Presupuesto asignado) |
| **Alertas configuradas** | 4 alertas de presupuesto (Actual 50%, 80%, 100% y Forecasted 100%) |
| **Alertas activadas** | Ninguna (0) |
| **Coste observado** | €0,48 |
| **Recurso con mayor coste** | Máquina virtual (`vm-practica04-alumno01` con €0,21) |
| **Recursos eliminados** | Sí, todos los recursos contenidos en `rg-practica04-vm-alumno01` |
| **Observaciones** | El uso del estado desasignado (Stopped - deallocated) redujo los costes de cómputo. Todos los recursos contaron con sus 5 etiquetas requeridas. |

---

## 25. Ejercicio final

**1. ¿Qué alertas se habrán activado con umbrales Actual 50 %, 80 %, 100 % y Forecasted 100 %?**

- **Actual 50 % (25 €):** No activada. El gasto actual es de 22 €, por lo que no alcanza los 25 €.
- **Actual 80 % (40 €):** No activada. 22 € está por debajo del umbral de 40 €.
- **Actual 100 % (50 €):** No activada. El gasto real aún no ha sobrepasado el límite total del presupuesto.
- **Forecasted 100 % (50 €):** **ACTIVADA.** La proyección a fin de mes es de 68 €, superando el umbral asignado de 50 €.

**2. ¿Por qué el Forecasted Cost es tan superior al Actual Cost?**

El gasto real (22 €) representa únicamente los primeros 10 días del mes. Como las 3 máquinas virtuales detenidas están en estado *Stopped* (no desasignadas) y no existe un apagado automático configurado, Azure asume que las máquinas virtuales consumirán 68 euros en un mes.

**3. ¿Qué parte del gasto de las 3 VMs detenidas se podría eliminar sin borrarlas?**

Cambiar su estado a *Stopped (deallocated)* (desasignar): Azure libera el hardware reservado y detiene por completo la facturación por horas de ejecución.

**4. Ordena estas acciones de mayor a menor impacto en el ahorro inmediato:**

1. Desasignar las 3 VMs detenidas:
2. Configurar apagado automático en las 5 VMs:
3. Cambiar los discos de Premium SSD a Standard SSD:
4. Eliminar las IP públicas que no se usan:
5. Añadir Tags a todos los recursos:
