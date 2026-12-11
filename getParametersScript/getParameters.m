function output = getParameters()
    %% Typical flux paths

    function [lef,Aef,C1,C2] = constantArea(l,A)
        C1 = abs(l/A);
        C2 = abs(l/A^2);
        lef = C1^2/C2;
        Aef = C1/C2;
    end

    function [lef,Aef,C1,C2] = linearChangingArea(l,A1,A2)
        if abs(A2/A1 - 1) < 1e-9        % A1 = A2 -> constant area (avoid 0/0)
            C1 = abs(l/A1);
            C2 = abs(l/A1^2);
        else
            C1 = abs(l*log(A2/A1)/(A2-A1));
            C2 = abs(l/A1/A2);
        end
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

    Q = 12;                         % number of slots
    beta = pi/Q;                    % half angle between slots

    lFe = 0.050;                    % stator thickness
    kFe = 0.95;                     % lamination stacking factor
    h = kFe*lFe;                    % effective core depth

    Rr   = T{"$Dr", "Num"}/2*mm;    % rotor radius
    g    = T{"$g0","Num"}*mm;       % nominal airgap
    Ri   = Rr + g;                  % stator inner radius
    Rrin = T{"Rr_in", "Num"}*mm;    % rotor inner radius

    % slot parameters
    Bs0 = T{"Bs0","Num"}*mm;        % opening width
    Bs1 = T{"Bs1","Num"}*mm;        % wedge width
    Bs2 = T{"Bs2","Num"}*mm;        % body bottom width
    Hs0 = T{"Hs0","Num"}*mm;        % opening height
    Hs1 = T{"Hs1","Num"}*mm;        % wedge height
    Hs2 = T{"Hs2","Num"}*mm;        % body height
    Rs  = T{"Rs" ,"Num"}*mm;        % slot bottom rounding radius

    % Bs2 and hj may be given as expressions in the table (str2double -> NaN),
    % then they are computed from the same formulas as in the design file
    if isnan(Bs2)
        Bs2 = Bs1 + 2*Hs2*tan(beta);                          % parallel tooth flanks
    end
    hj = T{"hj", "Num"}*mm;         % stator yoke height
    if isnan(hj)
        hj = (2*(Ri + Hs0 + Hs1)*tan(beta) - Bs1)*cos(beta);
    end

    %% Points and angles

    Rb = [cos(beta), -sin(beta); sin(beta), cos(beta)];   % xy -> x'y'

    xc = Bs2/2 - Rs;                                      % distance of Sd from slot axis

    P0 = [Bs0/2; sqrt(Ri^2-(Bs0/2)^2)];                   % slot opening corner
    P1 = [Bs0/2; P0(2)+Hs0];                              % end of slot opening
    P2 = [Bs1/2; P1(2)+Hs1];                              % end of wedge
    P3 = [Bs2/2; P2(2)+Hs2];                              % start of slot bottom rounding
    Sj = [xc; xc*cot(beta)];                              % yoke arc centre (on y')

    P2p = Rb*P2;                                          % P2 in x'y'
    P3p = Rb*P3;                                          % P3 in x'y'

    yb = P3(2) + Rs;                                      % slot bottom
    rj = yb - Sj(2);                                      % inner yoke arc radius

    phis = 2*asin(Bs0/(2*Ri));                            % slot opening angle
    phit = 2*beta - phis;                                 % tooth angle

    theta = @(P) beta - atan(P(1)/P(2));                  % angle between S0-P and y'

    %% 1a: tooth tip (P0 -> P1)

    [P1al,P1aA] = linearChangingArea(norm(P1)-Ri, Ri*phit*h, 2*norm(P1)*theta(P1)*h);

    %% 1b: wedge (P1 -> P2)

    [P1bl,P1bA] = linearChangingArea(norm(P2)-norm(P1), 2*norm(P1)*theta(P1)*h, 2*norm(P2)*theta(P2)*h);

    %% 2: tooth (P2 -> plane E)

    [P2l,P2A] = linearChangingArea(P3p(2)-P2p(2), 2*abs(P2p(1))*h, 2*abs(P3p(1))*h);

    %% 3: stator node (ports T, L, R)

    % 3_TL: sector with centre SE
    r1 = Rs/2*(1+(1-sin(beta))/cos(beta));
    r2 = r1 + abs(P3p(1)) + hj/2;
    [~,~,C13TL] = tangentialArea(r1, r2, pi/2+beta, h);

    % 3_LR: yoke arc with centre Sj
    [~,~,C13LR] = tangentialArea(rj, rj+hj, 2*beta, h);

    % star arms, Aef = port cross-section
    C13Y = C13LR/2;                 % arm to yoke (L, R)
    C13T = C13TL - C13LR/2;         % arm to tooth (T)

    A3Y = hj*h;                     % port L, R
    A3T = 2*abs(P3p(1))*h;          % port T (plane E)

    P3yl = C13Y*A3Y;   P3yA = A3Y;
    P3tl = C13T*A3T;   P3tA = A3T;

    %% 4: bridge above slot

    [P4l,P4A] = constantArea(2*xc, hj*h);

    %% 5: rotor node (ports T, L, R)

    % 5_TL: corner via conformal map
    a = log(Rr/Rrin);
    b = phit;
    lTL = pi/8*(a+b);
    ATL = (a+b)/2*h;
    C15TL = lTL/ATL;

    % 5_LR: rotor arc under tooth
    [~,~,C15LR] = tangentialArea(Rrin, Rr, phit, h);

    % star arms, Aef = port cross-section
    C15t = C15LR/2;                 % arm to rotor yoke (L, R)
    C15r = C15TL - C15LR/2;         % arm to tooth (T)

    A5t = (Rr-Rrin)*h;              % port L, R
    A5r = Rr*phit*h;                % port T (rotor surface)

    P5tl = C15t*A5t;   P5tA = A5t;
    P5rl = C15r*A5r;   P5rA = A5r;

    %% 6: rotor path between slot openings

    [P6l,P6A] = tangentialArea(Rrin, Rr, phis, h);

    %% delta: air gap under tooth (Ri -> Rr)

    Ad1 = Ri*phit*h;                % stator side
    Ad2 = Rr*phit*h;                % rotor side
    [~,~,C1d] = linearChangingArea(g, Ad1, Ad2);
    Ad = g/C1d;                     % equivalent area, R = gap/(mu0*Ad)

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

    output.g0 = g;
    output.CSAps = Ad;              % air gap area

    output.NumOfSegments = Q/2;

    output.Nbias = T{"Nbias", "Num"};
    output.Nctrl = T{"Nctrl", "Num"};
    output.Ibias = T{"Ibias", "Num"};

    M400_50A_BH = readtable("B_H_M400-50A.xlsx",'VariableNamingRule','preserve');
    output.MaterialBH.H = M400_50A_BH.("H [Amps/m]");    % material H-curve
    output.MaterialBH.B = M400_50A_BH.("B [T]");         % material B-curve

    output.Rcoil = 5.0;             % winding resistance

end
