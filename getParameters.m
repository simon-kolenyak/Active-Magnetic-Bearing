function output = getParameters()
    %% Typical flux paths
    
    function [lef,Aef,C1,C2] = constantArea(l,A)
        C1 = abs(l/A);
        C2 = abs(l/A^2);
        lef = C1^2/C2;
        Aef = C1/C2;
    end
    
    function [lef,Aef,C1,C2] = linearChangingArea(l,A1,A2)
        C1 = abs(l*log(A2/A1)/(A2-A1));
        C2 = abs(l/A1/A2);
        lef = C1^2/C2;
        Aef = C1/C2;
    end
    
    function [lef,Aef,C1,C2] = radialArea(r1,r2,phi,h)
        C1 = abs(log(r2/r1)/phi/h);
        C2 = abs((1/r1-1/r2)/phi^2/h^2);
        lef = C1^2/C2;
        Aef = C1/C2;
    end
    
    function [lef,Aef,C1,C2] = tangentialArea(r1,r2,phi,h)
        C1 = abs(phi/h/log(r2/r1));
        C2 = abs(phi*(1/r1-1/r2)/h^2/log(r2/r1)^3);
        lef = C1^2/C2;
        Aef = C1/C2;
    end
    
    %% Stator and rotor dimensions
    
    c = readcell('PhysicalDimensions.xlsx');   % načte sloupec A
    c = string(c(2:end));                      % přeskočí hlavičku
    t = regexp(c, '^([^,]*),([^,]*),"(.*)"$', 'tokens', 'once');
    t = vertcat(t{:});
    T = table(t(:,1), t(:,2), t(:,3),'VariableNames', {'Name','Type','Value'});
    T.Num  = str2double(regexp(T.Value, '^-?[\d.]+', 'match', 'once'));
    T.Unit = regexp(T.Value, '(?<=^-?[\d.]+)[a-zA-Z]+$', 'match', 'once');
    T.Properties.RowNames = cellstr(T.Name);

    mm = 1e-3;

    Q = 12;             % number of slots
    beta = pi/Q;        % half angle between slots
    
    lfe = 0.050;        % total stator thickness
    kfe = 0.95;         % lamination stacking factor
    lef = lfe*kfe;      % effective stator thickness
    
    Rr = T{"$Dr", "Num"}/2*mm;      % rotor radius
    g0 = T{"$g0","Num"}*mm;         % nominal airgap
    Ri = Rr+g0;                     % stator inner radius
    hr = Rr - T{"Rr_in", "Num"}*mm; % rotor depth
    hj = T{"hj", "Num"}*mm;         % stator yoke height
    
    % slot parameters
    Bs0 = T{"Bs0","Num"}*mm;        % opening width   
    Bs1 = T{"Bs1","Num"}*mm;        % wedge width
    Bs2 = T{"Bs2","Num"}*mm;        % body bottom width
    Hs0 = T{"Hs0","Num"}*mm;        % opening height
    Hs1 = T{"Hs1","Num"}*mm;        % wedge height
    Hs2 = T{"Hs2","Num"}*mm;        % body height
    Rs  = T{"Rs" ,"Num"}*mm;        % slot inner rounding radius

    %% Stator tooth top
    
    pMatrix = [cos(beta),-sin(beta);sin(beta),cos(beta)];   % projection matrix into tooth axis
    
    Bs0Ri = [Bs0/2; sqrt(Ri^2-(Bs0/2)^2)];              % tooth corner point, slot coordinates
    Bs0RiP = pMatrix*Bs0Ri;                             % tooth corner point, tooth coordinates
    
    Bs0Hs0 = [Bs0/2; sqrt(Ri^2-(Bs0/2)^2)+Hs0];         % wedge/tooth transition  
    Bs0Hs0P = pMatrix*Bs0Hs0;                           % wedge/tooth transition, tooth coordinates
    
    r1 = Ri;
    r2 = sqrt(Bs0Hs0(1)^2+Bs0Hs0(2)^2);
    [P1al,P1aA] = linearChangingArea(r2-r1,2*Ri*atan(Bs0RiP(1)/Bs0RiP(2))*lef,2*r2*atan(Bs0Hs0P(1)/Bs0Hs0P(2))*lef);
    
    
    %% Stator tooth wedge
    
    Bs0Hs0 = [Bs0/2; sqrt(Ri^2-(Bs0/2)^2)+Hs0];         % wedge/tooth transition, slot coordinates
    Bs0Hs0P = pMatrix*Bs0Hs0;                           % wedge/tooth transition, tooth coordinates
    
    Bs1Hs1 = [Bs1/2; sqrt(Ri^2-(Bs0/2)^2)+Hs0+Hs1];     % wedge/tooth transition, slot coordinates  
    Bs1Hs1P = pMatrix*Bs1Hs1;                           % wedge/tooth transition, tooth coordinates
    
    r3 = sqrt(Bs1Hs1(1)^2+Bs1Hs1(2)^2);
    [P1bl,P1bA] = linearChangingArea(r3-r2,2*r2*atan(Bs0Hs0P(1)/Bs0Hs0P(2))*lef,2*r3*atan(Bs1Hs1P(1)/Bs1Hs1P(2))*lef);

    
    %% Stator tooth
    
    E = [(Bs2-Bs1)/2/Hs2*(Hs2+Rs)+Bs1/2; sqrt(Ri^2-(Bs0/2)^2)+Hs0+Hs1+Hs2+Rs];
    EP = pMatrix*E;
    
    [P2l,P2A] = linearChangingArea(EP(2)-Bs1Hs1P(2),EP(1)*2*lef,Bs1Hs1P(1)*2*lef);
    
    %%  Stator T section
    
    [P3yl,P3yA] = constantArea(EP(1),hj*lef);
    [P3tl,P3tA] = constantArea(hj/2,2*EP(1)*lef);
    
    %% Bridge above slot
    
    [P4l,P4A] = constantArea(2*E(1)+2*hj/2*beta, hj*lef);
    
    %% Radial + tangetial rotor flux path
    phis = 2*asin(Bs0/2/Ri);    % slot perceived angle
    phit = 2*beta - phis;       % tooth perceived angle
    rrm = Rr - hr/2;            % rotor flux max radial depth (half of rotor depth)
    rin = Rr - hr;              % rotor flux max axial depth
    
    [P5rl,P5rA] = radialArea(Rr,rrm,phit,lef);
    [P5tl,P5tA] = tangentialArea(Rr,rin,phit/2,lef);
    
    %% Rotor path between slot openings
    [P6l,P6A] = tangentialArea(rin,Rr,phis,lef);
    
    %% Output reluctance parameters
    
    output.P1a = [P1al,P1aA];
    output.P1b = [P1bl,P1bA];
    output.P2  = [P2l, P2A ];
    output.P3y = [P3yl,P3yA];
    output.P3t = [P3tl,P3tA];
    output.P4  = [P4l, P4A ];
    output.P5r = [P5rl,P5rA];
    output.P5t = [P5tl,P5tA];
    output.P6  = [P6l, P6A ];

    output.g0 = g0;
    output.CSAps = phit*Ri*lef;   % pole shoe area for air gap reluctance
    
    output.NumOfSegments = Q/2;

    output.Nbias = T{"Nbias", "Num"};
    output.Nctrl = T{"Nctrl", "Num"};
    output.Ibias = T{"Ibias", "Num"};
    
    M400_50A_BH = readtable("B_H_M400-50A.xlsx",'VariableNamingRule','preserve');
    output.MaterialBH.H = M400_50A_BH.("H [Amps/m]");    % material H-curve
    output.MaterialBH.B = M400_50A_BH.("B [T]");         % material B-curve
    
    output.Rcoil = 5.0;         % winding resistance

end