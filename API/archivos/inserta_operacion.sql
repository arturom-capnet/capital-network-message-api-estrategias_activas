USE [capnet_bmw_munchen_csl]
GO

/****** Object:  StoredProcedure [omsa].[insertar_operacion]    Script Date: 28/08/2020 11:18:56 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

ALTER PROCEDURE [omsa].[insertar_operacion] 
    @id_sucursal int,
    @id_asesor VARCHAR(50),
    @id_tecnico varchar(50),
    @no_placas VARCHAR(7),
    @fecha DATETIME,
    @cliente VARCHAR(100),
    @modelo VARCHAR(25),
    @color VARCHAR(25),
    @tiempo INT,
    @hora AS TIME,
    @ano INT,
    @vin VARCHAR(20),
    @servicio VARCHAR(100),
    @telefono varchar(10),
    @hora_cita as time
  AS
  BEGIN
    -- SET NOCOUNT ON added to prevent extra result sets from
    -- interfering with SELECT statements.
    SET NOCOUNT ON;
    set datefirst 1;

    INSERT into ra.ordenes_operaciones
    (id_sucursal, idChip, oChip, leftPX, topPX, idBlinsur, idAsesor, idTecnico, fecha, nombreDia, horaCita, noPlacas, Cliente, Vehiculo, Color, Ano, Cilindros, Servicio, tipoCliente, noOrden, noPrisma, colorPrisma, conCita, enUso, idServicio, oChipWidth, vhRecepcion, vhInventario, vhReparando, vhReprogramado, vhServCancelado, vin, servicioCapturado, telefonos, horaTolerancia, horaRecepcion, horaRampa, horaEntrega, horaAsesor, CarryOver, vhServTerminado, FECHA_AGENDADO, FECHA_ORIGINAL, Status, Status_OS, valet, USUARIO, ASYS_RENGLON, numcita, observaciones, iditem, id_hd)
    select
    @id_sucursal id_sucursal,
    1 idChip,
    'dgi' oChip,
    null leftPX,
    '100px' topPX,
    '' idBlinsur,
    @id_asesor idAsesor,
    @id_tecnico idTecnico,
    @fecha fecha,
    '0' nombreDia, --10
    @hora horaCita,
    @no_placas noPlacas,
    @cliente Cliente,
    @modelo Vehiculo,
    @color Color,
    @ano Ano,
    0 Cilindros,
    @tiempo Servicio,
    'internet' tipoCliente,
    '0' noOrden, --20
    '0' noPrisma,
    'internet' colorPrisma,
    0 conCita,
    0 enUso,
    0 idServicio,
    0 oChipWidth,
    0 vhRecepcion,
    0 vhInventario,
    0 vhReparando,
    0 vhReprogramado, --30
    0 vhServCancelado,
    @vin vin,
    @servicio servicioCapturado,
    @telefono telefonos,
    @hora_cita horaTolerancia,
    @hora horaRecepcion,
    @hora horaRampa,
    '00:00' horaEntrega,
    @hora_cita horaAsesor, 
    0 CarryOver,  --40
    0 vhServTerminado, 
    0 FECHA_AGENDADO, 
    0 FECHA_ORIGINAL, 
    'Pendiente' Status, 
    'Abierta' Status_OS, 
    0 valet,
    'internet' USUARIO, 
    isnull((select MAX(asys_renglon)+1 from ra.ordenes_operaciones where id_sucursal = @id_sucursal),0) ASYS_RENGLON, 
    (select max (numcita)+1000 from TablerosV4_BMW_Actualizacion.dbo.TB_CITAS) numcita, 
    '' observaciones, --50
    0  iditem,
    0 id_hd;
  end
GO


