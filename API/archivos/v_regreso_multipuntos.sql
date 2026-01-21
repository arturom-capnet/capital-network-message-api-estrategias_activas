USE [tablerov3_ford_mty]
GO

/****** Object:  View [dbo].[v_regreso_multipuntos]    Script Date: 14/09/2020 03:26:07 p. m. ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

/***********************************++++++++++++++++++++++++++++++***********

Autor: Eliu H.
Fecha: 14/sept/2020
Desc:  La vista alimenta al models de la sección de la API para obtener 
       los items de eReact-Ford y su ponderación.
       Nota: No funciona para SSL Lite.
       
****************************************************************************/


ALTER view [dbo].[v_regreso_multipuntos] as 
    with 
      cte_llantas as(
        SELECT 
          no_orden, 
          id_actividad,
          CASE WHEN estado = 'G' THEN 1
          WHEN estado = 'Y' THEN 100
          WHEN estado ='R' THEN 1000 end estado
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
          WHERE id_actividad in (13,18,24,29)
      ),

      cte_bateria as(
        SELECT 
          no_orden, 
          id_actividad,
          CASE WHEN estado = 'G' THEN 1
          WHEN estado = 'Y' THEN 100 
          WHEN estado ='R' THEN 1000 end estado
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
          WHERE id_actividad in (12)
      ),
      
      cte_balatas as (
        SELECT 
          no_orden, 
          id_actividad,
          CASE WHEN estado = 'G' THEN 1
          WHEN estado = 'Y' THEN 100
          WHEN estado ='R' THEN 1000 end estado
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
          WHERE id_actividad in (16,21,27,32)
      ),

      cte_discos as (

        SELECT 
          no_orden, 
          id_actividad,
          CASE WHEN estado = 'G' THEN 1
          WHEN estado = 'Y' THEN 100 
          WHEN estado ='R' THEN 1000 end estado
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
          WHERE id_actividad in (17,22,28,33)
      ),

      cte_tambores as (
        SELECT 
          no_orden, 
          id_actividad,
          CASE WHEN estado = 'G' THEN 1
          WHEN estado = 'Y' THEN 100 
          WHEN estado ='R' THEN 1000 end estado
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
          WHERE id_actividad in (23,34)
      ),

      cte_ordenes as (
        SELECT distinct
          no_orden 
        FROM [capnet_ford_monterrey].[ost].[seguimientos] WITH (NOLOCK)
        
 
      ),

      cte_suma_llantas as (
        SELECT 
          a.no_orden,
          llantas = sum(b.estado)

        FROM cte_ordenes as a 
          INNER JOIN cte_llantas as b on a.no_orden=b.no_orden
          
          GROUP BY a.no_orden
      ),

      cte_suma_balatas as (
        SELECT 
          a.no_orden,
          balatas = sum(b.estado)

        FROM cte_ordenes as a 
          INNER JOIN cte_balatas as b on a.no_orden=b.no_orden
          
          GROUP BY a.no_orden
      ),

      cte_suma_bateria as (
        SELECT 
          a.no_orden,
          bateria = sum(b.estado)

        FROM cte_ordenes as a 
          INNER JOIN cte_bateria as b on a.no_orden=b.no_orden
          
          GROUP BY a.no_orden
      ),

      cte_suma_tambores as (
        SELECT 
          a.no_orden,
          tambores = sum(b.estado)

        FROM cte_ordenes as a 
          INNER JOIN cte_tambores as b on a.no_orden=b.no_orden
          
          GROUP BY a.no_orden
      ),

      cte_suma_discos as (
        SELECT 
          a.no_orden,
          discos = sum(b.estado)

        FROM cte_ordenes as a 
          INNER JOIN cte_discos as b on a.no_orden=b.no_orden
          
          GROUP BY a.no_orden
      )

          SELECT
          a.no_orden,
          CASE 
          WHEN b.llantas <100 THEN 'LLANTAV'
          WHEN b.llantas between 100 and 999 THEN 'LLANTAA'
          WHEN b.llantas >=1000 THEN 'LLANTAR'
          end llantas,

          CASE 
          WHEN c.balatas <100 THEN 'BALATAV'
          WHEN c.balatas between 100 and 999 THEN 'BALATAA'
          WHEN c.balatas >=1000 THEN 'BALATAR'
          end balatas,
          
          CASE 
          WHEN d.discos <100 THEN 'DISCOV'
          WHEN d.discos between 100 and 999 THEN 'DISCOA'
          WHEN d.discos >=1000 THEN 'DISCOR'
          end discos,
     
          CASE 
          WHEN e.tambores <100 THEN 'TAMBORV'
          WHEN e.tambores between 100 and 999 THEN 'TAMBORA'
          WHEN e.tambores >=1000 THEN 'TAMBORR'
          end tambores,
          
          CASE 
          WHEN f.bateria <100 THEN 'BATEV'
          WHEN f.bateria between 100 and 999 THEN 'BATEA'
          WHEN f.bateria >=1000 THEN 'BATER'
          end bateria
          


          FROM cte_ordenes as a 
          INNER JOIN cte_suma_llantas AS b  ON a.no_orden=b.no_orden
          INNER JOIN cte_suma_balatas AS c ON a.no_orden=c.no_orden
          INNER JOIN cte_suma_discos AS d ON a.no_orden=d.no_orden
          INNER JOIN cte_suma_tambores AS e ON a.no_orden=e.no_orden
          INNER JOIN cte_suma_bateria AS f ON a.no_orden=f.no_orden
GO


